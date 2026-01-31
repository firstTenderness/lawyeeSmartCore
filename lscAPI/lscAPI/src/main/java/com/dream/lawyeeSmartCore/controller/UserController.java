package com.dream.lawyeeSmartCore.controller;


import com.dream.lawyeeSmartCore.pojo.Result;
import com.dream.lawyeeSmartCore.pojo.User;
import com.dream.lawyeeSmartCore.service.UserSevice;
import com.dream.lawyeeSmartCore.utils.Md5Util;
import com.dream.lawyeeSmartCore.utils.WxOpenid;
import com.dream.lawyeeSmartCore.utils.AliOssUtil;
import org.springframework.web.multipart.MultipartFile;
import org.hibernate.validator.constraints.URL;
import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.validation.annotation.Validated;
import org.springframework.web.bind.annotation.*;
import java.util.Map;


@RestController
@RequestMapping("/user")
@Validated
public class UserController {
    @Autowired
    private UserSevice userSevice;
    @Autowired
    private WxOpenid wxOpenid;


    @RequestMapping("/test")
    public Result test() {
        return Result.success();
    }
    /**
     * 用户注册
     * @param avatarUrl 用户头像地址
     * @param username 用户名
     * @param weCode 微信登录凭证code
     * @return 操作结果
     */

    @PostMapping("/register")
    public Result register(@RequestParam @URL String avatarUrl, String username, String weCode) {
        if (weCode == null || weCode.trim().isEmpty()) {
            return Result.error("code不能为空");
        }
        String openid = wxOpenid.getOpenid(weCode);
        if (openid == null) return Result.error("获取openid失败");

        User user = userSevice.findByOpenid(Md5Util.getMD5String(openid.trim()));
        if (user == null) {//未占用 //注册
            User newUser = userSevice.register(avatarUrl, username, openid);
            return Result.success(newUser);
        } else return Result.error("注册有问题，请联系客服");//占用
    }

    /**
     * 用户登录
     * @param params 包含code参数的Map对象
     * @return 登录结果的Result对象
     */
            
    @PostMapping("/login")
    public Result login(@RequestBody Map<String, String> params) {
        String code = params.get("code");
        if (code == null || code.trim().isEmpty()) return Result.error("code不能为空");

        String openid = wxOpenid.getOpenid(code); // 直接调用工具类方法获取openid

        if (openid == null) return Result.error("获取openid失败");

        User user = userSevice.findByOpenid(Md5Util.getMD5String(openid));
        if (user == null) return Result.error("用户不存在");

        return Result.success(user);
    }

    /**
     * 上传头像到阿里云OSS
     * @param file 头像文件
     * @return 上传后的图片URL
     */
    @PostMapping("/upload/avatar")
    public Result uploadAvatar(@RequestParam("file") MultipartFile file) {
        if (file.isEmpty()) {
            return Result.error("文件不能为空");
        }
        try {
            // 生成唯一的文件名
            String fileName = "avatar/" + System.currentTimeMillis() + "_" + file.getOriginalFilename();
            // 上传到阿里云OSS
            String url = AliOssUtil.uploadFile(fileName, file.getInputStream());
            return Result.success(url);
        } catch (Exception e) {
            e.printStackTrace();
            return Result.error("上传失败：" + e.getMessage());
        }
    }
}

