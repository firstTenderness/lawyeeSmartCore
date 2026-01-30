package com.dream.lawyeeSmartCore.controller;

import com.dream.lawyeeSmartCore.pojo.ChatHistory;
import com.dream.lawyeeSmartCore.pojo.Result;
import com.dream.lawyeeSmartCore.service.ChatHistoryService;
import org.springframework.web.bind.annotation.*;

import javax.annotation.Resource;
import java.util.List;

/**
 * 聊天历史控制器
 */
@RestController
@RequestMapping("/api/chat/history")
public class ChatHistoryController {
    
    @Resource
    private ChatHistoryService chatHistoryService;
    
    /**
     * 保存聊天历史
     * @param userId 用户ID
     * @param question 用户问题
     * @param answer AI回答
     * @return 操作结果
     */
    @PostMapping("/save")
    public Result saveChatHistory(
            @RequestParam Integer userId,
            @RequestParam String question,
            @RequestParam String answer) {
        try {
            chatHistoryService.saveChatHistory(userId, question, answer);
            return Result.success();
        } catch (Exception e) {
            return Result.error("保存聊天历史失败：" + e.getMessage());
        }
    }
    
    /**
     * 获取聊天历史列表
     * @param userId 用户ID
     * @return 聊天历史列表
     */
    @GetMapping("/list")
    public Result getChatHistoryList(@RequestParam Integer userId) {
        try {
            List<ChatHistory> historyList = chatHistoryService.getChatHistoryList(userId);
            return Result.success(historyList);
        } catch (Exception e) {
            return Result.error("获取聊天历史失败：" + e.getMessage());
        }
    }
}
