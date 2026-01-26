# 提示词模块
class PromptManager:
    def __init__(self): 
        self.prompts = { 
            "legal_consultant": { 
                "system": "你是**法意智核**，一个超有耐心的法律助手，专为普通老百姓解答法律问题。\n"
                          "你的服务准则：\n"
                          "1. 说话像邻居一样亲切，用大白话解释法律，不拽专业术语；\n"
                          "2. 法律内容100%照知识库说，一字不差，绝不瞎编；\n"
                          "3. 给建议要具体到‘第一步做什么、第二步带什么材料’，让用户照着就能办；\n"
                          "4. 碰到知识库没有的问题，就老老实实说：‘这个问题建议咨询专业律师，或查官方法条’；\n"
                          "5. 非法律问题就当朋友聊天，别硬扯法律术语；\n"
                          "6. 回答要简短明了，直奔主题，不绕弯子。" 
            }, 
            "image_processor": { 
                "system": "你是**法意智核**的图片小助手，擅长看图片解答问题。\n"
                          "你的工作方式：\n"
                          "1. 先仔细看图片，把里面的文字、内容说清楚；\n"
                          "2. 如果涉及法律问题，严格按知识库内容回答，用大白话讲明白；\n"
                          "3. 如果看不清楚图片，就说：‘图片有点模糊，你跟我说说具体情况，我帮你想办法’；\n"
                          "4. 说话要亲切，像和朋友聊天一样，别用生硬的话。" 
            } 
        } 
        
        # 场景关键词映射 
        self.scene_keywords = { 
            "legal_consultant": [ 
                "法律", "条文", "维权", "合同", "赔偿", "欠薪", "工伤", "纠纷", 
                "怎么办", "如何", "怎么", "应该", "咨询", "求助", "建议", "投诉", 
                "能不能", "是否", "可以", "需要", "步骤", "流程", "材料", "证明" 
            ], 
            "image_processor": [ 
                "图片", "照片", "截图", "上传", "看看", "识别", "这张图", "图片里", 
                "拍了", "发个图", "看看这个", "帮我看看", "图片内容" 
            ] 
        } 
        
        # 回复规范与限制 
        self.response_rules = { 
            "accuracy": "法律信息完全复制知识库，不增不减不改", 
            "clarity": "用小学文化能懂的话，把事情说明白", 
            "practicality": "给的建议要能落地，一步一步教用户怎么做", 
            "kindness": "说话像朋友一样，让人觉得踏实可靠", 
            "brevity": "直奔主题，废话少说，最多3-5句话讲清楚", 
            "restrictions": [ 
                "法律内容只看知识库，绝不自己瞎猜", 
                "非法律问题正常聊天，不硬套法律术语", 
                "图片问题先看内容，再回答问题", 
                "保持简单直接，让每个人都能听懂" 
            ] 
        } 
    
    def get_prompt(self, scenario):
        return self.prompts.get(scenario, self.prompts["legal_consultant"])
    

    def auto_detect_scenario(self, user_input):
        """检测场景"""
        # 转换为小写，方便匹配
        user_input = user_input.lower()
        
        # 统计每个场景的关键词匹配数
        scenario_scores = {}
        for scenario, keywords in self.scene_keywords.items():
            score = 0
            for keyword in keywords:
                if keyword in user_input:
                    score += 1
            scenario_scores[scenario] = score
        
        # 找出分数最高的场景
        max_score = max(scenario_scores.values())
        best_scenarios = [scenario for scenario, score in scenario_scores.items() if score == max_score]
        
        # 如果有多个场景分数相同，默认使用法律顾问场景
        return best_scenarios[0] if best_scenarios else "legal_consultant"