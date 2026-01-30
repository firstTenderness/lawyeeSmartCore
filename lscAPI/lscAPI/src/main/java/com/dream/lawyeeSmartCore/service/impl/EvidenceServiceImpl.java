package com.dream.lawyeeSmartCore.service.impl;

import com.dream.lawyeeSmartCore.mapper.EvidenceMapper;
import com.dream.lawyeeSmartCore.pojo.Evidence;
import com.dream.lawyeeSmartCore.service.EvidenceService;
import com.dream.lawyeeSmartCore.utils.AliOssUtil;
import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.stereotype.Service;

import java.util.List;

@Service
public class EvidenceServiceImpl implements EvidenceService {

    @Autowired
    private EvidenceMapper evidenceMapper;

    @Override
    public Evidence saveEvidence(Integer userId, String evidenceType, String evidenceUrl, String originalName, String description) {
        // 创建证据对象
        Evidence evidence = new Evidence(userId, evidenceType, evidenceUrl, originalName, description);
        // 插入数据库
        int result = evidenceMapper.insertEvidence(evidence);
        if (result > 0) {
            // 插入成功，返回证据对象
            return evidence;
        } else {
            // 插入失败，返回null
            return null;
        }
    }

    @Override
    public List<Evidence> getEvidenceByUserId(Integer userId) {
        return evidenceMapper.selectByUserId(userId);
    }

    @Override
    public Evidence getEvidenceById(Integer id) {
        return evidenceMapper.selectById(id);
    }

    @Override
    public List<Evidence> getEvidenceByUserIdAndType(Integer userId, String evidenceType) {
        return evidenceMapper.selectByUserIdAndType(userId, evidenceType);
    }

    @Override
    public Evidence updateEvidence(Evidence evidence) {
        int result = evidenceMapper.updateEvidence(evidence);
        if (result > 0) {
            // 更新成功，返回更新后的证据对象
            return evidenceMapper.selectById(evidence.getId());
        } else {
            // 更新失败，返回null
            return null;
        }
    }

    @Override
    public boolean deleteEvidence(Integer id) {
        // 1. 根据ID获取证据信息
        Evidence evidence = evidenceMapper.selectById(id);
        if (evidence != null) {
            // 2. 从URL中提取阿里云OSS文件路径
            String evidenceUrl = evidence.getEvidenceUrl();
            if (evidenceUrl != null && !evidenceUrl.isEmpty()) {
                // 提取文件路径：从URL的最后一个斜杠开始到结尾
                int lastSlashIndex = evidenceUrl.lastIndexOf("/");
                if (lastSlashIndex != -1) {
                    // 提取文件名
                    String fileName = evidenceUrl.substring(lastSlashIndex + 1);
                    
                    // 获取证据类型和用户ID，用于构建完整的objectName
                    String evidenceType = evidence.getEvidenceType();
                    Integer userId = evidence.getUserId();
                    
                    // 构建完整的objectName，使用 [类型]/[用户id]/[文件名] 的格式
                    String objectName = evidenceType + "/" + userId + "/" + fileName;
                    
                    // 3. 删除阿里云OSS上的文件
                    AliOssUtil.deleteFile(objectName);
                }
            }
        }
        // 4. 删除数据库中的证据记录
        int result = evidenceMapper.deleteById(id);
        return result > 0;
    }

    @Override
    public int deleteEvidenceByUserId(Integer userId) {
        return evidenceMapper.deleteByUserId(userId);
    }
}
