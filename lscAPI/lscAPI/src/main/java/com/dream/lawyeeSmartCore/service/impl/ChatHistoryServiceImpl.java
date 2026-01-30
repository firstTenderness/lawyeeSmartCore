package com.dream.lawyeeSmartCore.service.impl;

import com.dream.lawyeeSmartCore.mapper.ChatHistoryMapper;
import com.dream.lawyeeSmartCore.pojo.ChatHistory;
import com.dream.lawyeeSmartCore.service.ChatHistoryService;
import org.springframework.stereotype.Service;

import javax.annotation.Resource;
import java.util.List;
import java.util.UUID;

/**
 * 聊天历史服务实现类
 */
@Service
public class ChatHistoryServiceImpl implements ChatHistoryService {
    
    @Resource
    private ChatHistoryMapper chatHistoryMapper;
    
    @Override
    public void saveChatHistory(Integer userId, String question, String answer) {
        // 检查用户聊天历史数量
        int count = chatHistoryMapper.countByUserId(userId);
        // 如果达到或超过12条，删除最旧的一条
        if (count >= 12) {
            chatHistoryMapper.deleteOldestByUserId(userId);
        }
        // 创建聊天历史对象
        ChatHistory chatHistory = new ChatHistory();
        chatHistory.setUserId(userId);
        chatHistory.setSessionId(UUID.randomUUID().toString()); // 生成唯一会话ID
        chatHistory.setQuestion(question);
        chatHistory.setAnswer(answer);
        // 插入数据库
        chatHistoryMapper.insert(chatHistory);
    }
    
    @Override
    public List<ChatHistory> getChatHistoryList(Integer userId) {
        // 查询用户最新的12条聊天历史
        return chatHistoryMapper.findTop12ByUserIdOrderByCreateTimeDesc(userId);
    }
}
