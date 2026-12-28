"""
深度子空间聚类网络(DSC-Net)训练入口脚本

基于PyTorch Lightning框架实现，支持以下功能：
1. 数据集配置管理：COIL20、COIL100、ORL、EYaleB四种数据集的统一配置
2. 训练模式选择：预训练(Pretrain)、微调(Finetune)、完整流程(Full)
3. 训练日志记录：使用CSVLogger自动记录损失、准确率等指标
4. 模型保存与加载：预训练模型权重的保存和微调时的加载

训练流程：
    预训练阶段：训练不含自表达层的卷积自编码器，学习数据的低维表示
    微调阶段：在预训练模型基础上加入自表达层，联合优化重构损失、正则化损失和自表达损失

配置管理：
    使用 ConfigManager 从 YAML 文件加载默认配置，命令行参数可覆盖。
    详见 configs/default.yaml 和 config.py。
"""

# 标准库导入
import os        # 文件路径操作
import pprint    # 格式化输出
import re        # 正则表达式，用于解析epoch编号
import warnings  # 警告过滤
import scipy.io as sio  # 保存系数矩阵为 .mat 文件
from datetime import datetime  # 日志版本时间戳

# PyTorch Lightning相关导入
import pytorch_lightning as pl
import torch
from pytorch_lightning.callbacks import Callback, EarlyStopping  # 早停回调
from pytorch_lightning.loggers import CSVLogger       # CSV日志记录器

# 自定义模块导入
from config import ConfigManager  # 配置管理器
from models_lightning import (
    MatDataset,              # .mat格式数据集加载器
    ConvAEPreTrain, # 预训练卷积自编码器(LightningModule)
    ConvAE          # 含自表达层的DSC-Net(LightningModule)
)


def save_coef_mat(model, checkpoint_path):
    """
    如果模型包含 Coef 参数（ConvAE 微调模型），将其保存为 .mat 文件
    
    保存路径与 checkpoint_path 相同，但扩展名为 .mat。
    例如：model_epoch=050.pth → model_epoch=050_C.mat
    
    参数：
        model: PyTorch Lightning 模块（可能是 ConvAEPreTrain 或 ConvAE）
        checkpoint_path: 对应的检查点文件路径
    """
    if hasattr(model, 'Coef') and model.Coef is not None:
        coef_np = model.Coef.detach().cpu().numpy()
        mat_path = checkpoint_path.rsplit('.', 1)[0] + '_C.mat'
        sio.savemat(mat_path, {'C': coef_np})
        print(f"C矩阵已保存: {os.path.basename(mat_path)}")


class PeriodicSave(Callback):
    """
    定期保存检查点的回调
    
    每训练 every_n_epochs 轮，将检查点保存为 epoch 编号命名的文件
    （如 model_epoch=050.pth），方便追溯各阶段的模型状态。
    
    如果是微调模型（含 Coef 自表达系数矩阵），还会额外保存对应的
    .mat 文件，用于后续的 C 矩阵可视化和谱聚类评估。
    
    断点续训时自动加载最新的 epoch 编号检查点。
    """
    
    def __init__(self, save_path, every_n_epochs=50):
        """
        参数：
            save_path: 基础检查点保存路径（如 model.pth）
            every_n_epochs: 每隔多少轮保存一次
        """
        self.save_path = save_path
        self.every_n_epochs = every_n_epochs
        self.dir = os.path.dirname(save_path)
        base, ext = os.path.splitext(os.path.basename(save_path))
        self.base = base       # 文件名主体（如 "model"）
        self.ext = ext         # 扩展名（如 ".pth"）
    
    def on_train_epoch_end(self, trainer, pl_module):
        """每个epoch结束时检查是否需要保存"""
        epoch = trainer.current_epoch + 1
        if epoch % self.every_n_epochs == 0:
            # 保存为 epoch 编号文件: model_epoch=050.pth
            filename = f"{self.base}_epoch={epoch:03d}{self.ext}"
            filepath = os.path.join(self.dir, filename)
            os.makedirs(self.dir, exist_ok=True)
            trainer.save_checkpoint(filepath, weights_only=False)
            print(f"定期保存检查点 (Epoch {epoch}): {filename}")
            
            # 如果模型有 Coef 参数（微调阶段的 ConvAE），同时保存为 .mat
            save_coef_mat(pl_module, filepath)


def get_latest_checkpoint(dir, base_name, ext=".pth"):
    """
    在目录中查找 epoch 编号最大的检查点文件
    
    查找模式: {base_name}_epoch={数字}.{ext}
    例如: model_epoch=050.pth → epoch=50
    
    参数：
        dir: 检查点目录
        base_name: 文件名主体（如 "model"）
        ext: 扩展名（默认 ".pth"）
    
    返回：
        latest_path: 最新检查点的完整路径，未找到则返回 None
    """
    pattern = re.compile(rf'{re.escape(base_name)}_epoch=(\d+){re.escape(ext)}')
    latest_epoch = -1
    latest_path = None
    
    if not os.path.isdir(dir):
        return None
    
    for f in os.listdir(dir):
        match = pattern.match(f)
        if match:
            epoch = int(match.group(1))
            if epoch > latest_epoch:
                latest_epoch = epoch
                latest_path = os.path.join(dir, f)
    
    return latest_path


def main(cfg):
    """
    主函数：执行DSC-Net的完整训练流程
    
    参数：
        cfg: ConfigManager 实例，包含所有训练配置参数
    
    执行流程：
        1. 设置计算精度和随机种子，确保实验可复现
        2. 创建必要的目录
        3. 加载数据集配置和数据
        4. 根据训练模式执行预训练和/或微调
        5. 保存预训练模型，训练日志自动保存到logs目录
    
    训练模式说明：
        - pretrain: 仅执行预训练阶段，训练不含自表达层的ConvAE
        - finetune: 仅执行微调阶段，加载预训练模型并加入自表达层训练
        - full: 执行完整流程，先预训练再微调
    """
    # 设置PyTorch的float32矩阵乘法精度为medium，平衡精度和性能
    torch.set_float32_matmul_precision('medium')
    
    # 设置随机种子，确保实验结果可复现
    pl.seed_everything(cfg.seed)
    
    # 创建checkpoints目录，用于保存模型权重
    os.makedirs("./checkpoints", exist_ok=True)
    
    # 获取所选数据集的配置参数（从 ConfigManager 的 dataset_config 属性）
    ds_config = cfg.dataset_config
    
    # 加载数据集，MatDataset会自动处理.mat文件的读取和预处理
    # 包括：图像形状重塑、像素值归一化到[0,1]、标签格式转换
    dataset = MatDataset(ds_config.data_path, cfg.dataset)
    
    # 打印数据集信息，用于确认配置正确
    print(f"数据集: {cfg.dataset}")
    print(f"  样本数: {len(dataset)}")
    print(f"  类别数: {ds_config.num_class}")
    print(f"  图像尺寸: {ds_config.n_input}")
    print(f"  网络配置: kernel_size={ds_config.kernel_size}, n_hidden={ds_config.n_hidden}")
    
    # ========== 评估模式 ==========
    # 当 mode='evaluate' 时，加载模型检查点并显示重构结果，不执行训练
    if cfg.mode == 'evaluate':
        from eval_recon import eval_checkpoint
        
        # 根据 evaluate_model 参数选择模型类型（pretrain / finetune）
        model_type = cfg.evaluate_model
        if model_type == 'pretrain':
            model_path = ds_config.pretrain_model_path
        else:
            model_path = ds_config.finetune_model_path
        
        # 查找最新的 epoch 编号检查点
        ckpt_dir = os.path.dirname(model_path)
        ckpt_base = os.path.splitext(os.path.basename(model_path))[0]
        latest_ckpt = get_latest_checkpoint(ckpt_dir, ckpt_base)
        
        if latest_ckpt is None:
            print(f"错误: 未找到{model_type}模型检查点 (目录: {ckpt_dir})")
            if model_type == 'pretrain':
                print("请先执行预训练: python main.py --dataset {} --mode pretrain".format(cfg.dataset))
            else:
                print("请先执行微调: python main.py --dataset {} --mode finetune".format(cfg.dataset))
            return
        
        print(f"加载{model_type}模型: {latest_ckpt}")
        eval_checkpoint(
            latest_ckpt,
            ds_config._dict,  # 传给 eval_checkpoint 需要原始字典
            dataset,
            num_samples=cfg.evaluate_samples,
            save_path=cfg.evaluate_save_path,
            model_type=model_type,
            evaluate_c=cfg.evaluate_c,
        )
        return  # 评估完成后退出
    
    # ========== 预训练阶段 ==========
    # 当模式为'pretrain'或'full'时执行预训练
    if cfg.mode == 'pretrain' or cfg.mode == 'full':
        pprint.pprint("#########################################")
        pprint.pprint("#      预训练卷积自编码器 ConvAE      #")
        pprint.pprint("#########################################")
        
        # 检查是否存在已有的预训练检查点，支持断点续训
        # 优先加载 epoch 编号的最新检查点
        ckpt_dir = os.path.dirname(ds_config.pretrain_model_path)
        ckpt_base = os.path.splitext(os.path.basename(ds_config.pretrain_model_path))[0]
        latest_ckpt = get_latest_checkpoint(ckpt_dir, ckpt_base)
        
        ckpt_path = None
        if latest_ckpt is not None:
            print(f"检测到已有预训练模型: {latest_ckpt}")
            print("将加载已有模型继续进行预训练")
            # 从检查点加载模型，恢复模型权重、优化器状态和epoch计数
            pretrain_model = ConvAEPreTrain.load_from_checkpoint(latest_ckpt, weights_only=False)
            # 设置数据集（检查点中不保存数据集引用，需要重新设置）
            pretrain_model.set_dataset(dataset)
            ckpt_path = latest_ckpt  # 传给fit()以恢复训练状态
        else:
            # 没有已有检查点，从零开始创建新模型
            print("未检测到已有预训练模型，从零开始预训练")
            pretrain_model = ConvAEPreTrain(
                n_input=ds_config.n_input,       # 输入图像尺寸
                kernel_size=ds_config.kernel_size,# 卷积核大小配置
                n_hidden=ds_config.n_hidden,     # 隐藏层通道数配置
                lr=cfg.lr_pretrain,              # 预训练学习率
            )
            # 设置数据集，供DataLoader使用
            pretrain_model.set_dataset(dataset)
        
        # 创建预训练模型保存目录
        os.makedirs(os.path.dirname(ds_config.pretrain_model_path), exist_ok=True)
        
        # 初始化预训练Trainer
        trainer_pretrain = pl.Trainer(
            max_epochs=cfg.epoch_pretrain,              # 最大训练轮数
            callbacks=[
                EarlyStopping(                             # 早停回调，防止过拟合
                    monitor="train_loss",   # 监控训练损失
                    mode="min",              # 目标是最小化损失
                    patience=cfg.patience, # 连续patience轮损失不下降则停止
                ),
                PeriodicSave(                              # 定期保存检查点
                    save_path=ds_config.pretrain_model_path,
                    every_n_epochs=cfg.save_interval_pretrain,
                ),
            ],
            deterministic=True,          # 确定性模式，确保可复现
            log_every_n_steps=1,         # 每个step都记录日志（数据集小，批次少）
            logger=CSVLogger(            # CSV日志记录器
                "logs",                  # 日志保存目录
                name=f"pretrain_{cfg.dataset}",  # 日志文件名前缀
                version=datetime.now().strftime("%Y%m%d_%H%M%S"),  # 使用时间戳作为版本号
            ),
            enable_checkpointing=False,  # 预训练阶段不保存检查点（由PeriodicSave控制）
            accelerator='gpu' if torch.cuda.is_available() else 'cpu',  # 自动选择GPU/CPU
            devices='auto',              # 自动选择可用设备
        )
        
        # 开始预训练（如果已有检查点，则传入ckpt_path恢复训练状态）
        trainer_pretrain.fit(pretrain_model, ckpt_path=ckpt_path)
        
        # 保存最终检查点（epoch编号版本 + 标准路径版本）
        final_epoch = trainer_pretrain.current_epoch + 1
        base, ext = os.path.splitext(ds_config.pretrain_model_path)
        final_epoch_path = f"{base}_epoch={final_epoch:03d}{ext}"
        trainer_pretrain.save_checkpoint(final_epoch_path, weights_only=False)
        print(f"最终检查点已保存: {os.path.basename(final_epoch_path)}")
        # 同时保存标准路径版本，方便外部脚本引用
        trainer_pretrain.save_checkpoint(ds_config.pretrain_model_path, weights_only=False)
        print(f"预训练模型已保存到: {ds_config.pretrain_model_path}")
    
    # ========== 微调阶段 ==========
    # 当模式为'finetune'或'full'时执行微调
    if cfg.mode == 'finetune' or cfg.mode == 'full':
        pprint.pprint("#########################################")
        pprint.pprint("#    微调深度子空间聚类网络 DSC-Net    #")
        pprint.pprint("#########################################")
        
        # 初始化DSC-Net模型（含自表达层）
        # ConvAE：在预训练ConvAE基础上加入自表达系数矩阵
        # 联合优化：重构损失 + lambda1*正则化损失 + lambda2*自表达损失
        model = ConvAE(
            n_input=ds_config.n_input,       # 输入图像尺寸
            kernel_size=ds_config.kernel_size,# 卷积核大小配置
            n_hidden=ds_config.n_hidden,     # 隐藏层通道数配置
            reg_const1=cfg.reg1,             # lambda1：系数矩阵正则化权重
            reg_const2=cfg.reg2,             # lambda2：自表达损失权重
            lr=cfg.lr_finetune,              # 微调学习率
            eval_interval=cfg.eval_interval, # 谱聚类评估间隔
        )
        
        # 尝试加载预训练模型权重
        # 预训练权重仅包含编码器和解码器的参数，不包含自表达系数矩阵
        # 注意：必须在 set_dataset 之前加载，以便 SSC初始化使用编码器的潜在表示
        if os.path.exists(ds_config.pretrain_model_path):
            model.load_pretrained_weights(ds_config.pretrain_model_path)
        else:
            # 如果预训练模型不存在，使用随机初始化
            print(f"警告: 未找到预训练模型 {ds_config.pretrain_model_path}，使用随机初始化")

        # 设置数据集和后处理参数
        # 注意：自表达系数矩阵Coef的尺寸取决于数据集大小(batch_size=len(dataset))
        # set_dataset 内部会通过编码器提取潜在表示，并使用SSC初始化Coef
        model.set_dataset(
            dataset,
            num_class=ds_config.num_class,        # 类别数，用于谱聚类
            alpha=ds_config.alpha,                # 阈值比例，用于系数矩阵稀疏化
            subspace_dim=ds_config.subspace_dim,  # 子空间维度d
            affinity_alpha=ds_config.affinity_alpha,  # 亲和矩阵幂次
        )
        
        # 创建微调模型保存目录
        os.makedirs(os.path.dirname(ds_config.finetune_model_path), exist_ok=True)
        '''
        callbacks=[
                PeriodicSave(                              # 定期保存检查点
                    save_path=ds_config.finetune_model_path,
                    every_n_epochs=cfg.save_interval_finetune,
                ),
            ],
        '''
        # 初始化微调Trainer
        trainer_finetune = pl.Trainer(
            max_epochs=cfg.epoch_finetune,             # 最大微调轮数
            deterministic=True,                            # 确定性模式
            log_every_n_steps=1,                           # 每个step都记录日志（全批量训练，批次少）
            #gradient_clip_val=0.5,                         # 梯度裁剪，防止梯度爆炸
            logger=CSVLogger(                              # CSV日志记录器
                "logs",                                    # 日志保存目录
                name=f"finetune_{cfg.dataset}",             # 日志文件名前缀
                version=datetime.now().strftime("%Y%m%d_%H%M%S"),  # 使用时间戳作为版本号
            ),
            enable_checkpointing=False,                    # 不保存检查点（由PeriodicSave控制）
            accelerator='gpu' if torch.cuda.is_available() else 'cpu',
            devices='auto',
            enable_model_summary=False,
            #profiler="simple",
        )
        
        # 开始微调
        trainer_finetune.fit(model)
        
        # 保存最终微调模型（epoch编号版本 + 标准路径版本）
        final_epoch = trainer_finetune.current_epoch + 1
        base, ext = os.path.splitext(ds_config.finetune_model_path)
        final_epoch_path = f"{base}_epoch={final_epoch:03d}{ext}"
        trainer_finetune.save_checkpoint(final_epoch_path, weights_only=False)
        print(f"微调最终检查点已保存: {os.path.basename(final_epoch_path)}")
        save_coef_mat(model, final_epoch_path)
        trainer_finetune.save_checkpoint(ds_config.finetune_model_path, weights_only=False)
        print(f"微调模型已保存到: {ds_config.finetune_model_path}")
        save_coef_mat(model, ds_config.finetune_model_path)


if __name__ == "__main__":
    """
    程序入口：使用 ConfigManager 加载配置并启动训练
    
    配置加载顺序：
        1. configs/default.yaml 中的默认值
        2. 命令行参数覆盖（如 --dataset COIL20 --mode finetune）
    
    使用示例：
        # COIL20完整训练（预训练+微调）
        python main.py --dataset COIL20 --mode full
        
        # COIL20仅微调（使用预训练权重）
        python main.py --dataset COIL20 --mode finetune
        
        # 评估COIL20预训练模型的重构质量
        python main.py --dataset COIL20 --mode evaluate
        
        # 评估COIL20微调模型的重构质量
        python main.py --dataset COIL20 --mode evaluate --evaluate_model finetune
        
        # EYaleB评估，显示8张并保存对比图
        python main.py --dataset EYaleB --mode evaluate --evaluate_samples 8 --evaluate_save_path recon.png
        
        # EYaleB数据集训练，自定义参数
        python main.py --dataset EYaleB --mode finetune --epoch_finetune 50 --reg2 200.0
        
        # 使用自定义 YAML 配置文件
        python main.py --config configs/my_exp.yaml
    """
    
    # 创建配置管理器（自动加载 YAML 并解析命令行参数）
    cfg = ConfigManager()
    
    # 执行主函数
    main(cfg)