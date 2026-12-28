"""
DSC-Net 配置管理器

职责：
1. 从 YAML 文件加载默认配置
2. 从命令行参数解析用户输入，覆盖默认值
3. 提供统一的属性式访问接口
4. 自动提取当前数据集的专用配置（dataset_config）

优先级（后覆盖前）：
    YAML 默认值 < 命令行参数

使用示例：
    >>> from config import ConfigManager
    >>> cfg = ConfigManager()
    >>> cfg.seed           # 全局参数 → 42
    >>> cfg.mode           # 全局参数 → 'finetune'
    >>> cfg.dataset_config # 数据集配置 → {'n_input': [32,32], ...}
    >>> cfg.dataset_config.n_input  # → [32, 32]
    >>> cfg.dataset_config.data_path  # → 'Data/COIL20.mat'
"""

import os
import argparse
import yaml


class DatasetConfig:
    """
    数据集配置的命名空间包装器
    
    将字典转为属性访问（点号语法），方便 main.py 中使用。
    """

    def __init__(self, config_dict):
        self._dict = config_dict

    def __getattr__(self, name):
        if name == '_dict':
            raise AttributeError(name)
        if name in self._dict:
            return self._dict[name]
        raise AttributeError(f"数据集配置中不存在 '{name}'")

    def __getitem__(self, key):
        return self._dict[key]

    def get(self, key, default=None):
        return self._dict.get(key, default)

    def __contains__(self, key):
        return key in self._dict


class ConfigManager:
    """
    配置管理器
    
    加载顺序：
    1. 读取 YAML 配置文件作为默认值
    2. 解析命令行参数，覆盖 YAML 中对应的值
    
    访问方式：
        - cfg.seed               → 全局参数（属性式访问）
        - cfg.dataset_config     → 当前数据集的专用参数字典
        - cfg.dataset_config.n_input  → 数据集参数（属性式访问）
    """

    def __init__(self):
        self._raw = {}           # 合并后的原始字典
        self.dataset_config = DatasetConfig({})  # 当前数据集配置

        # 1. 先解析最小的 argparse，获取 --config 路径
        pre_parser = argparse.ArgumentParser(add_help=False)
        pre_parser.add_argument('--config', type=str, default='configs/default.yaml')
        pre_only, _ = pre_parser.parse_known_args()

        # 2. 加载 YAML 文件
        config_path = pre_only.config
        if os.path.exists(config_path):
            with open(config_path, 'r', encoding='utf-8') as f:
                self._raw = yaml.safe_load(f) or {}
        else:
            print(f"警告: 配置文件 {config_path} 不存在，使用空配置")

        # 3. 解析完整命令行参数，覆盖 YAML 值
        self._parse_cli()

        # 4. 提取当前数据集专用配置
        ds_name = self._raw.get('dataset', 'COIL20')
        all_datasets = self._raw.get('datasets', {})
        ds_config = all_datasets.get(ds_name, {})
        if not ds_config:
            print(f"警告: 数据集 '{ds_name}' 的配置未找到，使用空配置")
        self.dataset_config = DatasetConfig(ds_config)

    def _parse_cli(self):
        """解析命令行参数，覆盖 self._raw 中的对应值"""
        parser = argparse.ArgumentParser(
            description='DSC-Net 深度子空间聚类网络 - PyTorch Lightning 训练',
            add_help=True,
        )

        # --config 已在预解析中处理
        parser.add_argument('--config', type=str, default='configs/default.yaml',
                            help='配置文件路径（默认 configs/default.yaml）')

        # ---------- 基础配置 ----------
        parser.add_argument('--seed', type=int, default=None,
                            help='随机种子，确保实验可复现')
        parser.add_argument('--mode', type=str, default=None,
                            choices=['pretrain', 'finetune', 'full', 'evaluate'],
                            help='执行模式：pretrain(预训练)/finetune(微调)/full(完整流程)/evaluate(评估)')
        parser.add_argument('--dataset', type=str, default=None,
                            choices=['COIL20', 'COIL100', 'OR', 'EYaleB'],
                            help='数据集名称')

        # ---------- 评估模式 ----------
        parser.add_argument('--evaluate_model', type=str, default=None,
                            choices=['pretrain', 'finetune'],
                            help='评估的模型类型：pretrain(预训练)/finetune(微调)')
        parser.add_argument('--evaluate_samples', type=int, default=None,
                            help='评估时显示的样本数量')
        parser.add_argument('--evaluate_save_path', type=str, default=None,
                            help='重构对比图保存路径（None 则仅显示不保存）')
        parser.add_argument('--evaluate_c', action='store_true', default=None,
                            help='是否同时评估 C 矩阵（热力图、谱聚类、打印）')

        # ---------- 早停 & 保存 ----------
        parser.add_argument('--patience', type=int, default=None,
                            help='早停耐心值')
        parser.add_argument('--save_interval_pretrain', type=int, default=None,
                            help='预训练定期保存间隔（epoch）')
        parser.add_argument('--save_interval_finetune', type=int, default=None,
                            help='微调定期保存间隔（epoch）')

        # ---------- 训练轮数 ----------
        parser.add_argument('--epoch_pretrain', type=int, default=None,
                            help='预训练最大轮数（-1 无限制）')
        parser.add_argument('--epoch_finetune', type=int, default=None,
                            help='微调最大轮数（-1 无限制）')

        # ---------- 学习率 ----------
        parser.add_argument('--lr_pretrain', type=float, default=None,
                            help='预训练学习率')
        parser.add_argument('--lr_finetune', type=float, default=None,
                            help='微调学习率')

        # ---------- 损失函数权重 ----------
        parser.add_argument('--reg1', type=float, default=None,
                            help='系数矩阵正则化权重 (lambda1)')
        parser.add_argument('--reg2', type=float, default=None,
                            help='自表达损失权重 (lambda2)')

        # ---------- 评估 ----------
        parser.add_argument('--eval_interval', type=int, default=None,
                            help='谱聚类评估间隔（每隔多少epoch评估一次）')

        args = parser.parse_args()
        for key, value in vars(args).items():
            if value is not None and key != 'config':
                self._raw[key] = value

    # ---------- 属性式访问 ----------

    def __getattr__(self, name):
        """支持 cfg.xxx 方式访问全局配置"""
        if name.startswith('_'):
            raise AttributeError(name)
        if name in ('dataset_config',):
            # dataset_config 是常规实例属性，不会走到这里
            raise AttributeError(name)
        if name in self._raw:
            return self._raw[name]
        raise AttributeError(f"配置中不存在 '{name}'")

    def __repr__(self):
        return (f"ConfigManager(dataset={self._raw.get('dataset')}, "
                f"mode={self._raw.get('mode')})")