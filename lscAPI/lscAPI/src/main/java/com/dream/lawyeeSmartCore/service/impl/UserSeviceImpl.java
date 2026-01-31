package com.dream.lawyeeSmartCore.service.impl;

import com.dream.lawyeeSmartCore.mapper.UserMapper;
import com.dream.lawyeeSmartCore.pojo.User;
import com.dream.lawyeeSmartCore.service.UserSevice;
import com.dream.lawyeeSmartCore.utils.Md5Util;
import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.stereotype.Service;

@Service
public class UserSeviceImpl implements UserSevice {
    @Autowired
    private UserMapper userMapper;

    //根据用户名查询用户
    @Override
    public User findByUserName(String username) {
        User user = userMapper.findByUserName(username);
        return user;
    }

    //根据微信openid注册用户
    @Override
    public User register(String avatarUrl, String username, String wxOpenid) {
        String md5String = Md5Util.getMD5String(wxOpenid);
        userMapper.add(avatarUrl,username,md5String);
        // 注册成功后查询并返回新用户
        return userMapper.findByOpenid(md5String);
    }

    /**
     * 根据微信openid查询用户
     * @param wxOpenid 微信openid
     * @return 用户对象
     */
    //根据微信openid查询用户    
    @Override
    public User findByOpenid(String wxOpenid) {
        User user=userMapper.findByOpenid(wxOpenid);
        return user;
    }
}
