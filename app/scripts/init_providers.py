#!/usr/bin/env python3
"""
初始化大模型厂家数据脚本
"""

import asyncio
import sys
import os
from datetime import datetime

# 添加项目根目录到Python路径
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', '..'))

from app.core.database import init_db, get_mongo_db
from app.models.config import LLMProvider

async def init_providers():
    """初始化大模型厂家数据"""
    print("🚀 开始初始化大模型厂家数据...")
    
    # 初始化数据库连接
    await init_db()
    db = get_mongo_db()
    providers_collection = db.llm_providers
    
    # 预设厂家数据
    providers_data = [
        {
            "name": "openai",
            "display_name": "OpenAI",
            "description": "OpenAI是人工智能领域的领先公司，提供GPT系列模型",
            "website": "https://openai.com",
            "api_doc_url": "https://platform.openai.com/docs",
            "default_base_url": "https://api.openai.com/v1",
            "is_active": True,
            "supported_features": ["chat", "completion", "embedding", "image", "vision", "function_calling", "streaming"]
        },
        {
            "name": "anthropic",
            "display_name": "Anthropic",
            "description": "Anthropic专注于AI安全研究，提供Claude系列模型",
            "website": "https://anthropic.com",
            "api_doc_url": "https://docs.anthropic.com",
            "default_base_url": "https://api.anthropic.com",
            "is_active": True,
            "supported_features": ["chat", "completion", "function_calling", "streaming"]
        },
        
        {
            "name": "deepseek",
            "display_name": "DeepSeek",
            "description": "DeepSeek提供高性能的AI推理服务",
            "website": "https://www.deepseek.com",
            "api_doc_url": "https://platform.deepseek.com/api-docs",
            "default_base_url": "https://api.deepseek.com",
            "is_active": True,
            "supported_features": ["chat", "completion", "function_calling", "streaming"]
        },
        {
            "name": "dashscope",
            "display_name": "阿里云百炼",
            "description": "阿里云百炼大模型服务平台，提供通义千问等模型",
            "website": "https://bailian.console.aliyun.com",
            "api_doc_url": "https://help.aliyun.com/zh/dashscope/",
            "default_base_url": "https://dashscope.aliyuncs.com/compatible-mode/v1",
            "is_active": True,
            "supported_features": ["chat", "completion", "embedding", "function_calling", "streaming"]
        },
        
    ]
    
    # 清除现有数据
    await providers_collection.delete_many({})
    print("🧹 清除现有厂家数据")
    
    # 插入新数据
    for provider_data in providers_data:
        provider_data["created_at"] = datetime.utcnow()
        provider_data["updated_at"] = datetime.utcnow()
        
        result = await providers_collection.insert_one(provider_data)
        print(f"✅ 添加厂家: {provider_data['display_name']} (ID: {result.inserted_id})")
    
    print(f"🎉 成功初始化 {len(providers_data)} 个厂家数据")

if __name__ == "__main__":
    asyncio.run(init_providers())
