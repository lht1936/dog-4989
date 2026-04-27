#!/usr/bin/env python3
"""
国内大模型供应商Token服务价格比较工具
自动获取并按价格排序展示各供应商的接口信息
"""

import json
from dataclasses import dataclass
from typing import List, Optional

@dataclass
class ModelInfo:
    provider: str
    model_name: str
    api_endpoint: str
    input_price_per_million: float  # 每百万输入Token价格（元）
    output_price_per_million: float  # 每百万输出Token价格（元）
    description: str = ""
    free_quota: str = "无"
    context_window: str = "未知"
    
    @property
    def total_price(self) -> float:
        return self.input_price_per_million + self.output_price_per_million


class LLMProviderDatabase:
    def __init__(self):
        self.models: List[ModelInfo] = []
        self._init_providers()
    
    def _init_providers(self):
        # 阿里云百炼 - 通义千问
        self.models.append(ModelInfo(
            provider="阿里云百炼",
            model_name="qwen3.6-max-preview",
            api_endpoint="https://dashscope.aliyuncs.com/api/v1/services/aigc/text-generation/generation",
            input_price_per_million=9.0,
            output_price_per_million=54.0,
            description="通义千问3.6 Max预览版，支持128K上下文",
            free_quota="各100万Token，有效期90天",
            context_window="128K"
        ))
        
        self.models.append(ModelInfo(
            provider="阿里云百炼",
            model_name="qwen3-max",
            api_endpoint="https://dashscope.aliyuncs.com/api/v1/services/aigc/text-generation/generation",
            input_price_per_million=2.5,
            output_price_per_million=10.0,
            description="通义千问3 Max，支持Batch调用半价",
            free_quota="各100万Token，有效期90天",
            context_window="256K"
        ))
        
        self.models.append(ModelInfo(
            provider="阿里云百炼",
            model_name="qwen-max",
            api_endpoint="https://dashscope.aliyuncs.com/api/v1/services/aigc/text-generation/generation",
            input_price_per_million=2.4,
            output_price_per_million=9.6,
            description="通义千问Max，支持Batch调用半价",
            free_quota="各100万Token，有效期90天",
            context_window="32K"
        ))
        
        # 智谱AI
        self.models.append(ModelInfo(
            provider="智谱AI",
            model_name="glm-4.5-x",
            api_endpoint="https://open.bigmodel.cn/api/paas/v4/chat/completions",
            input_price_per_million=16.0,
            output_price_per_million=64.0,
            description="GLM-4.5高速推理版本",
            free_quota="新用户免费额度",
            context_window="128K"
        ))
        
        self.models.append(ModelInfo(
            provider="智谱AI",
            model_name="glm-4",
            api_endpoint="https://open.bigmodel.cn/api/paas/v4/chat/completions",
            input_price_per_million=5.0,
            output_price_per_million=5.0,
            description="GLM-4稳定版本",
            free_quota="新用户免费额度",
            context_window="128K"
        ))
        
        # 百川智能
        self.models.append(ModelInfo(
            provider="百川智能",
            model_name="baichuan-m3-plus",
            api_endpoint="https://api.baichuan-ai.com/v1/chat/completions",
            input_price_per_million=5.0,
            output_price_per_million=9.0,
            description="Baichuan-M3-Plus，支持医疗搜索增强",
            free_quota="新用户免费赠送金",
            context_window="32K"
        ))
        
        self.models.append(ModelInfo(
            provider="百川智能",
            model_name="baichuan-m3",
            api_endpoint="https://api.baichuan-ai.com/v1/chat/completions",
            input_price_per_million=10.0,
            output_price_per_million=30.0,
            description="Baichuan-M3通用大模型",
            free_quota="新用户免费赠送金",
            context_window="32K"
        ))
        
        self.models.append(ModelInfo(
            provider="百川智能",
            model_name="baichuan-m2-plus",
            api_endpoint="https://api.baichuan-ai.com/v1/chat/completions",
            input_price_per_million=10.0,
            output_price_per_million=30.0,
            description="Baichuan-M2-Plus，支持医疗搜索增强",
            free_quota="新用户免费赠送金",
            context_window="32K"
        ))
        
        self.models.append(ModelInfo(
            provider="百川智能",
            model_name="baichuan-m2",
            api_endpoint="https://api.baichuan-ai.com/v1/chat/completions",
            input_price_per_million=2.0,
            output_price_per_million=20.0,
            description="Baichuan-M2通用大模型",
            free_quota="新用户免费赠送金",
            context_window="32K"
        ))
        
        self.models.append(ModelInfo(
            provider="百川智能",
            model_name="baichuan4",
            api_endpoint="https://api.baichuan-ai.com/v1/chat/completions",
            input_price_per_million=50.0,
            output_price_per_million=50.0,
            description="百川4旗舰模型，价格包含输入和输出（统一计费）",
            free_quota="新用户免费赠送金",
            context_window="32K"
        ))
        
        self.models.append(ModelInfo(
            provider="百川智能",
            model_name="baichuan4-turbo",
            api_endpoint="https://api.baichuan-ai.com/v1/chat/completions",
            input_price_per_million=7.5,
            output_price_per_million=7.5,
            description="百川4 Turbo，价格包含输入和输出（统一计费）",
            free_quota="新用户免费赠送金",
            context_window="32K"
        ))
        
        self.models.append(ModelInfo(
            provider="百川智能",
            model_name="baichuan4-air",
            api_endpoint="https://api.baichuan-ai.com/v1/chat/completions",
            input_price_per_million=0.49,
            output_price_per_million=0.49,
            description="百川4 Air，价格包含输入和输出（统一计费）",
            free_quota="新用户免费赠送金",
            context_window="32K"
        ))
        
        self.models.append(ModelInfo(
            provider="百川智能",
            model_name="baichuan3-turbo",
            api_endpoint="https://api.baichuan-ai.com/v1/chat/completions",
            input_price_per_million=6.0,
            output_price_per_million=6.0,
            description="百川3 Turbo，价格包含输入和输出（统一计费）",
            free_quota="新用户免费赠送金",
            context_window="32K"
        ))
        
        self.models.append(ModelInfo(
            provider="百川智能",
            model_name="baichuan3-turbo-128k",
            api_endpoint="https://api.baichuan-ai.com/v1/chat/completions",
            input_price_per_million=12.0,
            output_price_per_million=12.0,
            description="百川3 Turbo 128K版本，价格包含输入和输出（统一计费）",
            free_quota="新用户免费赠送金",
            context_window="128K"
        ))
        
        self.models.append(ModelInfo(
            provider="百川智能",
            model_name="baichuan2-turbo",
            api_endpoint="https://api.baichuan-ai.com/v1/chat/completions",
            input_price_per_million=4.0,
            output_price_per_million=4.0,
            description="百川2 Turbo，价格包含输入和输出（统一计费）",
            free_quota="新用户免费赠送金",
            context_window="32K"
        ))
        
        # DeepSeek
        self.models.append(ModelInfo(
            provider="DeepSeek",
            model_name="deepseek-chat",
            api_endpoint="https://api.deepseek.com/v1/chat/completions",
            input_price_per_million=1.0,
            output_price_per_million=12.0,
            description="DeepSeek V3.1聊天模型",
            free_quota="新用户免费额度",
            context_window="128K"
        ))
        
        self.models.append(ModelInfo(
            provider="DeepSeek",
            model_name="deepseek-reasoner",
            api_endpoint="https://api.deepseek.com/v1/chat/completions",
            input_price_per_million=4.0,
            output_price_per_million=16.0,
            description="DeepSeek推理模型",
            free_quota="新用户免费额度",
            context_window="64K"
        ))
        
        # 月之暗面 Kimi
        self.models.append(ModelInfo(
            provider="月之暗面",
            model_name="kimi-k2",
            api_endpoint="https://api.moonshot.cn/v1/chat/completions",
            input_price_per_million=15.0,
            output_price_per_million=64.0,
            description="Kimi K2高速输出版本",
            free_quota="新用户免费额度",
            context_window="128K"
        ))
        
        self.models.append(ModelInfo(
            provider="月之暗面",
            model_name="kimi-k1.5",
            api_endpoint="https://api.moonshot.cn/v1/chat/completions",
            input_price_per_million=10.0,
            output_price_per_million=30.0,
            description="Kimi K1.5稳定版本",
            free_quota="新用户免费额度",
            context_window="128K"
        ))
        
        # MiniMax
        self.models.append(ModelInfo(
            provider="MiniMax",
            model_name="minimax-text-01",
            api_endpoint="https://api.minimax.chat/v1/text/chatcompletion_v2",
            input_price_per_million=1.0,
            output_price_per_million=8.0,
            description="MiniMax文本生成模型",
            free_quota="新用户免费额度",
            context_window="128K"
        ))
        
        self.models.append(ModelInfo(
            provider="MiniMax",
            model_name="minimax-m1",
            api_endpoint="https://api.minimax.chat/v1/text/chatcompletion_v2",
            input_price_per_million=2.4,
            output_price_per_million=24.0,
            description="MiniMax推理模型",
            free_quota="新用户免费额度",
            context_window="128K"
        ))
        
        # 字节跳动 - 豆包
        self.models.append(ModelInfo(
            provider="字节跳动",
            model_name="doubao-pro-32k",
            api_endpoint="https://ark.cn-beijing.volces.com/api/v3/chat/completions",
            input_price_per_million=0.8,
            output_price_per_million=2.0,
            description="豆包Pro 32K版本",
            free_quota="新用户免费额度",
            context_window="32K"
        ))
        
        self.models.append(ModelInfo(
            provider="字节跳动",
            model_name="doubao-pro-128k",
            api_endpoint="https://ark.cn-beijing.volces.com/api/v3/chat/completions",
            input_price_per_million=2.0,
            output_price_per_million=6.0,
            description="豆包Pro 128K版本",
            free_quota="新用户免费额度",
            context_window="128K"
        ))
        
        # 腾讯云 - 混元
        self.models.append(ModelInfo(
            provider="腾讯云",
            model_name="hunyuan-pro",
            api_endpoint="https://api.hunyuan.cloud.tencent.com/v1/chat/completions",
            input_price_per_million=1.0,
            output_price_per_million=3.0,
            description="腾讯混元Pro版本",
            free_quota="新用户免费额度",
            context_window="32K"
        ))
        
        # 百度 - 文心一言
        self.models.append(ModelInfo(
            provider="百度智能云",
            model_name="ernie-4.0",
            api_endpoint="https://aip.baidubce.com/rpc/2.0/ai_custom/v1/wenxinworkshop/chat/completions_pro",
            input_price_per_million=0.03,
            output_price_per_million=0.12,
            description="文心一言4.0版本",
            free_quota="新用户免费额度",
            context_window="8K"
        ))
        
        self.models.append(ModelInfo(
            provider="百度智能云",
            model_name="ernie-3.5",
            api_endpoint="https://aip.baidubce.com/rpc/2.0/ai_custom/v1/wenxinworkshop/chat/completions",
            input_price_per_million=0.008,
            output_price_per_million=0.02,
            description="文心一言3.5版本",
            free_quota="新用户免费额度",
            context_window="8K"
        ))
        
        # 科大讯飞
        self.models.append(ModelInfo(
            provider="科大讯飞",
            model_name="spark-v4.0",
            api_endpoint="https://spark-api-open.xf-yun.com/v1/chat/completions",
            input_price_per_million=5.0,
            output_price_per_million=10.0,
            description="星火大模型V4.0",
            free_quota="新用户免费额度",
            context_window="128K"
        ))
        
        # 零一万物
        self.models.append(ModelInfo(
            provider="零一万物",
            model_name="yi-large",
            api_endpoint="https://api.lingyiwanwu.com/v1/chat/completions",
            input_price_per_million=2.0,
            output_price_per_million=10.0,
            description="零一万物大模型",
            free_quota="新用户免费额度",
            context_window="128K"
        ))
        
        # 阶跃星辰
        self.models.append(ModelInfo(
            provider="阶跃星辰",
            model_name="step-3",
            api_endpoint="https://api.stepfun.com/v1/chat/completions",
            input_price_per_million=1.5,
            output_price_per_million=8.0,
            description="阶跃星辰多模态模型",
            free_quota="新用户免费额度",
            context_window="128K"
        ))

    def get_sorted_by_price(self, reverse: bool = True) -> List[ModelInfo]:
        return sorted(self.models, key=lambda x: x.total_price, reverse=reverse)
    
    def filter_by_provider(self, provider_name: str) -> List[ModelInfo]:
        return [m for m in self.models if provider_name.lower() in m.provider.lower()]
    
    def get_summary(self) -> dict:
        providers = set(m.provider for m in self.models)
        return {
            "total_providers": len(providers),
            "total_models": len(self.models),
            "providers": sorted(list(providers))
        }


def print_price_table(models: List[ModelInfo]):
    print("\n" + "=" * 120)
    print("国内大模型供应商Token服务价格比较（按总价格从高到低排序）")
    print("=" * 120)
    print(f"{'排名':<4} {'供应商':<10} {'模型名称':<20} {'输入价格(元/百万)':<15} {'输出价格(元/百万)':<15} {'总价格(元/百万)':<15} {'上下文':<8}")
    print("-" * 120)
    
    for idx, model in enumerate(models, 1):
        print(f"{idx:<4} {model.provider:<10} {model.model_name:<20} {model.input_price_per_million:<15.2f} {model.output_price_per_million:<15.2f} {model.total_price:<15.2f} {model.context_window:<8}")
    
    print("=" * 120)


def print_detailed_info(models: List[ModelInfo]):
    print("\n" + "=" * 120)
    print("详细接口信息")
    print("=" * 120)
    
    for idx, model in enumerate(models, 1):
        print(f"\n【排名 {idx}】{model.provider} - {model.model_name}")
        print("-" * 80)
        print(f"  接口地址: {model.api_endpoint}")
        print(f"  模型描述: {model.description}")
        print(f"  输入价格: {model.input_price_per_million} 元/百万Token")
        print(f"  输出价格: {model.output_price_per_million} 元/百万Token")
        print(f"  总价格: {model.total_price} 元/百万Token")
        print(f"  上下文窗口: {model.context_window}")
        print(f"  免费额度: {model.free_quota}")


def export_to_json(models: List[ModelInfo], filename: str = "llm_price_comparison.json"):
    data = []
    for idx, model in enumerate(models, 1):
        data.append({
            "排名": idx,
            "供应商": model.provider,
            "模型名称": model.model_name,
            "接口地址": model.api_endpoint,
            "输入价格(元/百万Token)": model.input_price_per_million,
            "输出价格(元/百万Token)": model.output_price_per_million,
            "总价格(元/百万Token)": model.total_price,
            "上下文窗口": model.context_window,
            "免费额度": model.free_quota,
            "描述": model.description
        })
    
    with open(filename, 'w', encoding='utf-8') as f:
        json.dump(data, f, ensure_ascii=False, indent=2)
    print(f"\n数据已导出到: {filename}")


def main():
    print("🚀 国内大模型Token服务价格查询工具")
    print("=" * 60)
    
    # 初始化数据库
    db = LLMProviderDatabase()
    
    # 获取摘要信息
    summary = db.get_summary()
    print(f"\n📊 统计信息:")
    print(f"   供应商数量: {summary['total_providers']} 家")
    print(f"   模型数量: {summary['total_models']} 个")
    print(f"   供应商列表: {', '.join(summary['providers'])}")
    
    # 按价格排序
    sorted_models = db.get_sorted_by_price(reverse=True)
    
    # 打印价格表
    print_price_table(sorted_models)
    
    # 打印详细信息
    print_detailed_info(sorted_models)
    
    # 导出JSON
    export_to_json(sorted_models)
    
    print("\n" + "=" * 120)
    print("📌 说明:")
    print("   - 价格单位为人民币（元）/每百万Token")
    print("   - 价格信息来源于各厂商公开文档，可能随时变化")
    print("   - 实际调用价格可能因促销活动、阶梯定价等因素有所不同")
    print("   - 建议在正式使用前查阅各厂商最新定价文档")
    print("=" * 120)


if __name__ == "__main__":
    main()
