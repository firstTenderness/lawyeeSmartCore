package com.dream.lawyeeSmartCore.mapper;

import com.dream.lawyeeSmartCore.pojo.ChatHistory;
import org.apache.ibatis.annotations.*;

import java.util.List;

/**
 * 聊天历史Mapper接口
 */
@Mapper
public interface ChatHistoryMapper {
    
    /**
     * 插入聊天历史
     */
    @Insert("INSERT INTO chat_history (user_id, session_id, question, answer) VALUES (#{userId}, #{sessionId}, #{question}, #{answer})")
    void insert(ChatHistory chatHistory);
    
    /**
     * 统计用户聊天历史数量
     */
    @Select("SELECT COUNT(*) FROM chat_history WHERE user_id = #{userId}")
    int countByUserId(Integer userId);
    
    /**
     * 删除用户最旧的聊天历史
     */
    @Delete("DELETE FROM chat_history WHERE user_id = #{userId} ORDER BY create_time ASC LIMIT 1")
    void deleteOldestByUserId(Integer userId);
    
    /**
     * 查询用户最新的12条聊天历史
     */
    @Select("SELECT id, session_id, question, answer, create_time FROM chat_history WHERE user_id = #{userId} ORDER BY create_time DESC LIMIT 12")
    List<ChatHistory> findTop12ByUserIdOrderByCreateTimeDesc(Integer userId);
}
