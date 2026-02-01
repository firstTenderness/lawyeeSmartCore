package com.dream.lawyeeSmartCore.controller;

import com.dream.lawyeeSmartCore.pojo.Result;
import org.springframework.web.bind.annotation.PostMapping;
import org.springframework.web.bind.annotation.RequestMapping;
import org.springframework.web.bind.annotation.RequestParam;
import org.springframework.web.bind.annotation.RestController;
import org.springframework.web.multipart.MultipartFile;

import java.io.File;
import java.io.IOException;
import java.time.LocalDateTime;
import java.time.format.DateTimeFormatter;

@RestController
@RequestMapping("/audio")
public class audioController {

    // 音频文件保存路径
    private static final String AUDIO_SAVE_PATH = "d:\\Race\\RaceCode\\lscAPI\\lscAPI\\src\\main\\resources\\audio";

    /**
     * 上传音频文件
     * @param audio 音频文件
     * @return 上传结果
     */
    @PostMapping("/upload")
    public Result uploadAudio(@RequestParam("audio") MultipartFile audio) {
        if (audio.isEmpty()) {
            return Result.error("音频文件不能为空");
        }

        try {
            // 确保保存目录存在
            File saveDir = new File(AUDIO_SAVE_PATH);
            if (!saveDir.exists()) {
                saveDir.mkdirs();
            }

            // 生成唯一的文件名
            String originalFilename = audio.getOriginalFilename();
            String fileExtension = "";
            if (originalFilename != null && originalFilename.contains(".")) {
                fileExtension = originalFilename.substring(originalFilename.lastIndexOf("."));
            }

            // 使用时间戳生成唯一文件名
            String timestamp = LocalDateTime.now().format(DateTimeFormatter.ofPattern("yyyyMMddHHmmssSSS"));
            String fileName = "audio_" + timestamp + fileExtension;

            // 保存文件
            File saveFile = new File(saveDir, fileName);
            audio.transferTo(saveFile);

            // 返回保存成功的信息
            return Result.success("音频文件上传成功"+fileName);
        } catch (IOException e) {
            e.printStackTrace();
            return Result.error("音频文件上传失败：" + e.getMessage());
        }
    }
}
