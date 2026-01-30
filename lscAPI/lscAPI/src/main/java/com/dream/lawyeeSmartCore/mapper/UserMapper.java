package com.dream.lawyeeSmartCore.mapper;


import com.dream.lawyeeSmartCore.pojo.User;
import org.apache.ibatis.annotations.Insert;
import org.apache.ibatis.annotations.Mapper;
import org.apache.ibatis.annotations.Select;


@Mapper
public interface UserMapper {
    
    /**
     * 根据用户名查询用户
     * @param username 用户名
     * @return 用户对象
     */
    @Select("select * from user where username = #{username}")
    User findByUserName(String username);

    /**
     * 新增用户
     * @param avatarUrl 用户头像URL
     * @param username 用户名
     * @param wxOpenid 微信openid
     */
    @Insert("insert into user(username,user_pic,wx_openid,create_time,update_time)" +
            " values(#{username},#{avatarUrl},#{wxOpenid},now(),now())")
    void add(String avatarUrl, String username, String wxOpenid);

    /**
     * 根据微信openid查询用户
     * @param wxOpenid 微信openid
     * @return 用户对象
     */
    @Select("select * from user where wx_openid = #{wxOpenid}")
    User findByOpenid(String wxOpenid);
}
