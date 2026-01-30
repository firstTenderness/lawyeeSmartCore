package com.dream.lawyeeSmartCore.service;

import com.dream.lawyeeSmartCore.pojo.ChatHistory;

import java.util.List;

/**
 * 聊天历史服务接口
 */
public interface ChatHistoryService {
    
    /**
     * 保存聊天历史
     * @param userId 用户ID
     * @param question 用户问题
     * @param answer AI回答
     */
    void saveChatHistory(Integer userId, String question, String answer);
    
    /**
     * 获取用户聊天历史列表
     * @param userId 用户ID
     * @return 聊天历史列表
     */
    List<ChatHistory> getChatHistoryList(Integer userId);
}
