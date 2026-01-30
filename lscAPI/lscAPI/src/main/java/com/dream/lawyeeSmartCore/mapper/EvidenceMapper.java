package com.dream.lawyeeSmartCore.mapper;

import com.dream.lawyeeSmartCore.pojo.Evidence;
import org.apache.ibatis.annotations.Mapper;
import org.apache.ibatis.annotations.Param;

import java.util.List;

@Mapper
public interface EvidenceMapper {
    /**
     * 插入证据记录
     * @param evidence 证据对象
     * @return 影响的行数
     */
    int insertEvidence(Evidence evidence);

    /**
     * 根据用户ID查询证据列表
     * @param userId 用户ID
     * @return 证据列表
     */
    List<Evidence> selectByUserId(@Param("userId") Integer userId);

    /**
     * 根据证据ID查询证据
     * @param id 证据ID
     * @return 证据对象
     */
    Evidence selectById(@Param("id") Integer id);

    /**
     * 根据用户ID和证据类型查询证据列表
     * @param userId 用户ID
     * @param evidenceType 证据类型
     * @return 证据列表
     */
    List<Evidence> selectByUserIdAndType(@Param("userId") Integer userId, @Param("evidenceType") String evidenceType);

    /**
     * 更新证据信息
     * @param evidence 证据对象
     * @return 影响的行数
     */
    int updateEvidence(Evidence evidence);

    /**
     * 根据证据ID删除证据
     * @param id 证据ID
     * @return 影响的行数
     */
    int deleteById(@Param("id") Integer id);

    /**
     * 根据用户ID删除证据
     * @param userId 用户ID
     * @return 影响的行数
     */
    int deleteByUserId(@Param("userId") Integer userId);
}
