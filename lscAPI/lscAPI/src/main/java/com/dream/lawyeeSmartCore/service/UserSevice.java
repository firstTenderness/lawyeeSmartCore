package com.dream.lawyeeSmartCore.service;

import com.dream.lawyeeSmartCore.pojo.User;

public interface UserSevice{
    /**
     * 根据用户名查询用户
     * @param username 用户名
     * @return 用户对象
     */
    User findByUserName(String username);

    /**
     * 根据微信openid注册用户
     * @param avatarUrl 用户头像地址
     * @param username 用户名
     * @param wxOpenid 微信openid
     * @return 新注册的用户对象
     */
    User register(String avatarUrl, String username, String wxOpenid);

    /**
     * 根据微信openid查询用户
     * @param wxOpenid 微信openid
     * @return 用户对象
     */
    User findByOpenid(String wxOpenid);
}
