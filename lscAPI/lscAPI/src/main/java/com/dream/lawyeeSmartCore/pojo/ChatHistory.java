package com.dream.lawyeeSmartCore.pojo;

import com.fasterxml.jackson.annotation.JsonIgnore;
import lombok.Data;

import java.util.Date;

/**
 * 聊天历史实体类
 */
@Data
public class ChatHistory {
    private Integer id; // 聊天历史ID
    @JsonIgnore
    private Integer userId; // 用户ID
    private String sessionId; // 会话ID
    private String question; // 用户问题
    private String answer; // AI回答
    private Date createTime; // 创建时间
    private Date updateTime; // 更新时间
}
