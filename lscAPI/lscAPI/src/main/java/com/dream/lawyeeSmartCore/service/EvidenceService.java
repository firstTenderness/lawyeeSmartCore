package com.dream.lawyeeSmartCore.service;

import com.dream.lawyeeSmartCore.pojo.Evidence;

import java.util.List;

public interface EvidenceService {
    /**
     * 保存证据
     * @param userId 用户ID
     * @param evidenceType 证据类型
     * @param evidenceUrl 证据URL
     * @param originalName 原始文件名
     * @param description 证据描述
     * @return 保存的证据对象
     */
    Evidence saveEvidence(Integer userId, String evidenceType, String evidenceUrl, String originalName, String description);

    /**
     * 根据用户ID获取证据列表
     * @param userId 用户ID
     * @return 证据列表
     */
    List<Evidence> getEvidenceByUserId(Integer userId);

    /**
     * 根据证据ID获取证据
     * @param id 证据ID
     * @return 证据对象
     */
    Evidence getEvidenceById(Integer id);

    /**
     * 根据用户ID和证据类型获取证据列表
     * @param userId 用户ID
     * @param evidenceType 证据类型
     * @return 证据列表
     */
    List<Evidence> getEvidenceByUserIdAndType(Integer userId, String evidenceType);

    /**
     * 更新证据
     * @param evidence 证据对象
     * @return 更新后的证据对象
     */
    Evidence updateEvidence(Evidence evidence);

    /**
     * 删除证据
     * @param id 证据ID
     * @return 是否删除成功
     */
    boolean deleteEvidence(Integer id);

    /**
     * 根据用户ID删除所有证据
     * @param userId 用户ID
     * @return 删除的证据数量
     */
    int deleteEvidenceByUserId(Integer userId);
}
