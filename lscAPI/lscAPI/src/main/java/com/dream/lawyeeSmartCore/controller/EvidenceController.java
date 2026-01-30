package com.dream.lawyeeSmartCore.controller;

import com.dream.lawyeeSmartCore.pojo.Evidence;
import com.dream.lawyeeSmartCore.pojo.Result;
import com.dream.lawyeeSmartCore.service.EvidenceService;
import com.dream.lawyeeSmartCore.utils.AliOssUtil;
import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.web.bind.annotation.*;
import org.springframework.web.multipart.MultipartFile;

import java.util.List;

@RestController
@RequestMapping("/api/evidence")
public class EvidenceController {

    @Autowired
    private EvidenceService evidenceService;

    /**
     * 上传证据文件到阿里云OSS并保存证据信息
     * @param file 证据文件
     * @param userId 用户ID
     * @param evidenceType 证据类型：photo、audio、document、image
     * @param description 证据描述
     * @return 保存的证据信息
     */
    @PostMapping("/upload")
    public Result uploadEvidence(
            @RequestParam("file") MultipartFile file,
            @RequestParam("userId") Integer userId,
            @RequestParam("evidenceType") String evidenceType,
            @RequestParam(value = "originalName", required = false) String originalName,
            @RequestParam(value = "description", required = false) String description) {
        if (file.isEmpty()) {
            return Result.error("文件不能为空");
        }
        String fileName = null;
        try {
            // 确定原始文件名
            String finalOriginalName = originalName != null && !originalName.isEmpty() ? originalName : file.getOriginalFilename();
            
            // 生成唯一的文件名，使用 [类型]/[用户id]/[时间戳]_[原始文件名] 的格式
			fileName = evidenceType + "/" + userId + "/" + System.currentTimeMillis() + "_" + finalOriginalName;
			// 上传到阿里云OSS
			String ossUrl = AliOssUtil.uploadFile(fileName, file.getInputStream());
            // 保存证据信息到数据库
            Evidence evidence = evidenceService.saveEvidence(userId, evidenceType, ossUrl, finalOriginalName, description);
            if (evidence != null) {
                return Result.success(evidence);
            } else {
                // 数据库保存失败，删除已上传的阿里云文件
                AliOssUtil.deleteFile(fileName);
                return Result.error("保存证据失败");
            }
        } catch (Exception e) {
            e.printStackTrace();
            // 发生异常，删除已上传的阿里云文件
            if (fileName != null) {
                AliOssUtil.deleteFile(fileName);
            }
            return Result.error("上传失败：" + e.getMessage());
        }
    }

    /**
     * 获取用户的证据列表
     * @param userId 用户ID
     * @return 证据列表
     */
    @GetMapping("/list")
    public Result getEvidenceList(@RequestParam("userId") Integer userId) {
        try {
            List<Evidence> evidenceList = evidenceService.getEvidenceByUserId(userId);
            return Result.success(evidenceList);
        } catch (Exception e) {
            e.printStackTrace();
            return Result.error("获取证据列表失败：" + e.getMessage());
        }
    }

    /**
     * 根据证据类型获取用户的证据列表
     * @param userId 用户ID
     * @param evidenceType 证据类型
     * @return 证据列表
     */
    @GetMapping("/list/type")
    public Result getEvidenceListByType(
            @RequestParam("userId") Integer userId,
            @RequestParam("evidenceType") String evidenceType) {
        try {
            List<Evidence> evidenceList = evidenceService.getEvidenceByUserIdAndType(userId, evidenceType);
            return Result.success(evidenceList);
        } catch (Exception e) {
            e.printStackTrace();
            return Result.error("获取证据列表失败：" + e.getMessage());
        }
    }

    /**
     * 获取证据详情
     * @param id 证据ID
     * @return 证据详情
     */
    @GetMapping("/detail")
    public Result getEvidenceDetail(@RequestParam("id") Integer id) {
        try {
            Evidence evidence = evidenceService.getEvidenceById(id);
            if (evidence != null) {
                return Result.success(evidence);
            } else {
                return Result.error("证据不存在");
            }
        } catch (Exception e) {
            e.printStackTrace();
            return Result.error("获取证据详情失败：" + e.getMessage());
        }
    }

    /**
     * 更新证据信息
     * @param evidence 证据信息
     * @return 更新后的证据信息
     */
    @PutMapping("/update")
    public Result updateEvidence(@RequestBody Evidence evidence) {
        try {
            Evidence updatedEvidence = evidenceService.updateEvidence(evidence);
            if (updatedEvidence != null) {
                return Result.success(updatedEvidence);
            } else {
                return Result.error("更新证据失败");
            }
        } catch (Exception e) {
            e.printStackTrace();
            return Result.error("更新证据失败：" + e.getMessage());
        }
    }

    /**
     * 删除证据
     * @param id 证据ID
     * @return 删除结果
     */
    @DeleteMapping("/delete")
    public Result deleteEvidence(@RequestParam("id") Integer id) {
        try {
            boolean result = evidenceService.deleteEvidence(id);
            if (result) {
                return Result.success("删除成功");
            } else {
                return Result.error("删除失败");
            }
        } catch (Exception e) {
            e.printStackTrace();
            return Result.error("删除失败：" + e.getMessage());
        }
    }
}
