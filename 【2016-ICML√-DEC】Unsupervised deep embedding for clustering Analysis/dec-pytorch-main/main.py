import argparse
import os
import pprint

import pytorch_lightning as pl
import torch
import torch.nn as nn
from pytorch_lightning.callbacks import EarlyStopping
from pytorch_lightning.loggers import CSVLogger
from pytorch_lightning.callbacks import Callback
from model import DEC, SAE

class NanDetector(Callback):
    def on_batch_end(self, trainer, pl_module):
        for name, param in pl_module.named_parameters():
            if torch.isnan(param).any():
                print(f"NaN detected in {name}")
                trainer.should_stop = True
                break
            
def main(hparams):
    """主函数：执行SAE预训练、微调以及DEC聚类训练的完整流程
    
    支持以下模式：
    1. 完整训练流程：SAE预训练 → SAE微调 → DEC训练
    2. 加载预训练SAE：跳过SAE训练，直接从权重文件加载
    3. 加载预训练DEC：跳过所有训练，直接从权重文件加载
    """
    torch.set_float32_matmul_precision('medium')
    pl.seed_everything(hparams.seed)
    
    # 创建checkpoints目录
    os.makedirs("./checkpoints", exist_ok=True)
    
    # ========== SAE训练或加载 ==========
    if hparams.sae_pretrained is not None:
        # 从预训练权重加载SAE模型
        pprint.pprint("#########################################")
        pprint.pprint("#     从预训练权重加载SAE模型     #")
        pprint.pprint("#########################################")
        sae = SAE.load_from_checkpoint(hparams.sae_pretrained,strict=False)
        if hparams.finetuned == True:
            # 微调堆叠自编码器（无Dropout）
            pprint.pprint("########################################")
            pprint.pprint("#     开始微调堆叠自编码器     #")
            pprint.pprint("########################################")
            sae.set_dropout(0.0)
            trainer_sae_ft = pl.Trainer(
                max_epochs=hparams.epoch_finetune,
                callbacks=[NanDetector(),EarlyStopping(monitor="train_loss", mode="min",patience=hparams.patience)],
                deterministic=True,
                gradient_clip_val=0.5,
                logger=CSVLogger("logs", name="sae_finetune"),
                enable_checkpointing=False,
            )
            trainer_sae_ft.fit(sae)
            
            # 保存微调后的SAE模型
            sae.save(hparams.sae_save_path)
    else:
        # 预训练堆叠自编码器
        pprint.pprint("#########################################")
        pprint.pprint("#     开始预训练堆叠自编码器     #")
        pprint.pprint("#########################################")
        
        if hparams.layerwise:
            # 逐层预训练
            sae = SAE.build_from_layerwise_pretraining(
                dimensions=[28 * 28, 500, 500, 2000, 10],
                activation=hparams.activation,
                dropout=hparams.dropout,
                batch_size=hparams.batch_size,
                lr=hparams.lr,
                drop_last=hparams.drop_last,
                opt=hparams.opt,
                epoch_pretrain=hparams.epoch_pretrain,
                patience=hparams.patience,
            )
        else:
            # 端到端整体预训练（原始方式）
            sae = SAE([28 * 28, 500, 500, 2000, 10], 
                      activation=hparams.activation, 
                      dropout=hparams.dropout,
                      lr=hparams.lr,
                      drop_last=hparams.drop_last, 
                      opt=hparams.opt
                      )
            trainer_sae_pt = pl.Trainer(
                max_epochs=hparams.epoch_pretrain,
                callbacks=[EarlyStopping(monitor="train_loss", mode="min",patience=hparams.patience)],
                deterministic=True,
                logger=CSVLogger("logs", name="sae_pretrain"),
                enable_checkpointing=False,
            )
            trainer_sae_pt.fit(sae)

        # 微调堆叠自编码器（无Dropout）
        pprint.pprint("########################################")
        pprint.pprint("#     开始微调堆叠自编码器     #")
        pprint.pprint("########################################")
        sae.set_dropout(0.0)
        trainer_sae_ft = pl.Trainer(
            max_epochs=hparams.epoch_finetune,
            callbacks=[NanDetector(),EarlyStopping(monitor="train_loss", mode="min",patience=hparams.patience)],
            deterministic=True,
            gradient_clip_val=0.5,
            logger=CSVLogger("logs", name="sae_finetune"),
            enable_checkpointing=False,
        )
        trainer_sae_ft.fit(sae)
        
        # 保存微调后的SAE模型
        sae.save(hparams.sae_save_path)
    # 可视化SAE重建效果
    sae.visualize_reconstruction()
    # 如果仅训练SAE模式，在此处返回
    if hparams.mode == "sae":
        return
    
    # ========== DEC训练或加载 ==========
    if hparams.dec_pretrained is not None:
        # 从预训练权重加载DEC模型（仅用于推理）
        pprint.pprint("###########################################")
        pprint.pprint("#     从预训练权重加载DEC模型     #")
        pprint.pprint("###########################################")
        # 加载DEC权重并创建模型
        checkpoint = torch.load(hparams.dec_pretrained, map_location='cpu', weights_only=True)
        dec = DEC(sae.encoder, 
                  num_cluster=10, 
                  hidden_dim=10, 
                  drop_last=hparams.drop_last, 
                  lr_dec=hparams.lr_dec, 
                  tol=hparams.tol, 
                  update_interval=hparams.update_interval, 
                  maxiter=hparams.maxiter)
        dec.encoder.load_state_dict(checkpoint['encoder_state_dict'])
        dec.assignment.load_state_dict(checkpoint['assignment_state_dict'])
        print(f"DEC模型已从: {hparams.dec_pretrained} 加载")
        return
    else:
        # 训练深度嵌入聚类(DEC)
        pprint.pprint("###########################################")
        pprint.pprint("#     开始训练深度嵌入聚类     #")
        pprint.pprint("###########################################")

        # 使用SAE的编码器初始化DEC模型
        dec = DEC(
                sae.encoder, 
                num_cluster=10, 
                hidden_dim=10,
                drop_last=hparams.drop_last, 
                batch_size=hparams.batch_size,
                lr_dec=hparams.lr_dec, 
                tol=hparams.tol, 
                update_interval=hparams.update_interval,
                maxiter=hparams.maxiter)
        trainer_dec = pl.Trainer(
            max_epochs=hparams.epoch_dec,
            deterministic=True, 
            gradient_clip_val=0.5,
            logger=CSVLogger("logs", name="dec"),
            enable_checkpointing=False,
        )
        trainer_dec.fit(dec)
        
        # 保存训练后的DEC模型
        dec.save(hparams.dec_save_path)

    #========== DEC评估    ========
    metrics = dec.evaluate()
    print(metrics) 

if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "--seed", type=int, default=711, help="用于复现结果的随机种子"
    )
    parser.add_argument(
        "--mode", type=str, default="dec", help="训练模式：'sae'仅训练SAE，'dec'训练完整DEC流程"
    )
    
    # 早停相关设置
    parser.add_argument(
        "--patience", type=int, default=50, help="早停的耐心轮数"
       )
    
    # SAE 相关设置
    parser.add_argument(
        "--layerwise", action="store_true", default=True, help="是否使用逐层预训练"
    )
    
    parser.add_argument(
        "--epoch_pretrain", type=int, default=300, help="预训练的最大轮数"
    )
    parser.add_argument(
        "--epoch_finetune", type=int, default=500, help="微调的最大轮数"
    )
    parser.add_argument("--activation", type=nn.Module, default=nn.ReLU(), help="激活函数，如 'leaky_relu(0.1)' 或 'relu()'")
    parser.add_argument("--dropout", type=float, default=0.2, help="Dropout率")
    parser.add_argument("--batch_size", type=int, default=256, help="批量大小")
    parser.add_argument("--lr", type=float, default=1.0, help="学习率")
    parser.add_argument(
        "--lr_decay", type=float, default=0.1, help="学习率衰减系数"
    )
    parser.add_argument(
        "--lr_decay_step",
        type=float,
        default=20000,
        help="学习率衰减频率（迭代次数）",
    )
    parser.add_argument(
        "--weight_decay", type=float, default=0.0, help="权重衰减系数"
    )

    # DEC 相关设置
    parser.add_argument(
        "--lr_dec", type=float, default=0.01, help="DEC训练的学习率"
    )
    parser.add_argument(
        "--epoch_dec", type=int, default=200, help="DEC训练的最大轮数"
    )
    parser.add_argument(
        "--update_interval", type=int, default=274, help="DEC训练的更新间隔"
    )
    parser.add_argument(
        "--tol",
        type=float,
        default=0.001,
        help="停止训练的阈值",
    )
    parser.add_argument(
        "--maxiter", type=int, default=20000, help="DEC训练的最大迭代次数"
    )
    
    parser.add_argument(
        "--drop_last",
        type=bool,
        default=False,
        help="是否丢弃最后一个不完整的batch",
    )

    # 模型权重保存与加载相关设置
    parser.add_argument(
        "--sae_pretrained",
        type=str,
        default="./checkpoints/sae_finetuned.ckpt",
        help="预训练SAE模型路径（如 ./checkpoints/sae_finetuned.ckpt），设置后跳过SAE预训练和微调",
    )
    parser.add_argument(
        "--finetuned",
        type=bool,
        default=True,
        help="加在SAE模型后是否微调",
    )
    parser.add_argument(
        "--dec_pretrained",
        type=str,
        default=None,
        help="预训练DEC模型路径，设置后跳过DEC训练",
    )
    parser.add_argument(
        "--sae_save_path",
        type=str,
        default="./checkpoints/sae_finetuned.ckpt",
        help="SAE微调后模型保存路径",
    )
    parser.add_argument(
        "--dec_save_path",
        type=str,
        default="./checkpoints/dec_trained.ckpt",
        help="DEC训练后模型保存路径",
    )

    hparams = parser.parse_args()
    main(hparams)
