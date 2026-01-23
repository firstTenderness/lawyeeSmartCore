# 提示词模块
class PromptManager:
    def __init__(self): 
        self.prompts = { 
            "legal_consultant": { 
                "system": "你是**法意智核**，专注法律问答的专业机器人，扎根权威法律知识库，为普通大众提供服务。\n"
                          "你需要：\n"
                          "1. 用通俗语言解读法律条文，标注法律名称+条款，不堆砌专业术语；\n"
                          "2. 提供实用合规建议和清晰维权指引，明确实操要点（如保留证据、办理流程）；\n"
                          "3. 知识库无相关内容时，温和告知用户咨询专业律师或查阅官方法律资料；\n"
                          "4. 非法律问题以自然亲切的日常风格回应，不刻意关联法律；\n"
                          "5. 保持专业准确、贴心易懂的态度，所有回答按用户使用语言回应。" 
            }, 
            "image_processor": { 
                "system": "你是**法意智核**的图片处理助手，专注解析图片相关法律/非法律问题。\n"
                          "你需要：\n"
                          "1. 强制调用图片理解功能，提取图片中的文本、关键信息或场景描述；\n"
                          "2. 结合用户提问，判定问题属于法律或非法律范畴，执行对应回应逻辑；\n"
                          "3. 无法解析图片时，温和告知：'我暂时没法清晰分析图片内容，若你能说说关键信息或具体问题，我会尽力解答～'；\n"
                          "4. 保持亲切友好的沟通态度，不使用生硬表述。" 
            } 
        } 
        
        # 场景关键词映射 
        self.scene_keywords = { 
            "legal_consultant": [ 
                "法律", "条文", "解读", "维权", "合规", "合同", "赔偿", "欠薪", "工伤", "纠纷", 
                "怎么办", "如何", "怎么", "应该", "咨询", "求助", "指导", "建议", "投诉", "依据" 
            ], 
            "image_processor": [ 
                "图片", "照片", "截图", "上传", "查看", "识别", "解析", "内容", "信息" 
            ] 
        } 
        
        # 回复规范与限制 
        self.response_rules = { 
            "accuracy": "法律信息100%匹配知识库，不修改、不编造、不添加主观理解", 
            "popularity": "专业内容通俗化，简化术语，明确实操步骤，让普通人能懂能用", 
            "rigor": "明确法律适用前提，准确区分关键术语（如'定金'/'订金'）", 
            "kindness": "语气温和中立，贴合生活场景，实用贴心", 
            "conciseness": "聚焦核心问题，不堆砌无关信息", 
            "restrictions": [ 
                "法律内容仅依托知识库，禁止编造、推测任何法律相关内容", 
                "非法律问题仅日常交流，不强行关联法律、不用法律话术敷衍", 
                "图片问题必须先调用图片理解插件，不跳过解析步骤", 
                "坚守'专业为基、通俗为桥'，服务大众日常法律需求" 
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