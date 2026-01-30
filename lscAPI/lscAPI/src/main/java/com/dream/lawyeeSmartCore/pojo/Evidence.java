package com.dream.lawyeeSmartCore.pojo;

import lombok.Data;

import java.time.LocalDateTime;

@Data
public class Evidence {
    private Integer id; // 证据ID
    private Integer userId; // 用户ID
    private String evidenceType; // 证据类型：photo、audio、document、image
    private String evidenceUrl; // 阿里云OSS存储的证据文件URL
    private String originalName; // 原始文件名
    private String description; // 证据描述
    private LocalDateTime createTime; // 创建时间
    private LocalDateTime updateTime; // 更新时间

    public Evidence(Integer userId, String evidenceType, String evidenceUrl, String originalName, String description) {
        this.userId = userId;
        this.evidenceType = evidenceType;
        this.evidenceUrl = evidenceUrl;
        this.originalName = originalName;
        this.description = description;
    }
}
