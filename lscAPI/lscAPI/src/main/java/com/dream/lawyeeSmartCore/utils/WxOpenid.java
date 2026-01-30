package com.dream.lawyeeSmartCore.utils;

import com.fasterxml.jackson.core.type.TypeReference;
import com.fasterxml.jackson.databind.ObjectMapper;
import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.beans.factory.annotation.Value;
import org.springframework.stereotype.Component;
import org.springframework.web.client.RestTemplate;

import java.util.Map;

@Component
public class WxOpenid {

    @Value("${wechat.mini.appid}")
    private String appid;
    @Value("${wechat.mini.secret}")
    private String secret;
    @Autowired
    private ObjectMapper objectMapper;

    @Autowired
    private RestTemplate restTemplate;
    public String getOpenid(String code){
        try {
            String wxApiUrl = String.format(
                    "https://api.weixin.qq.com/sns/jscode2session?appid=%s&secret=%s&js_code=%s&grant_type=authorization_code",
                    appid, secret, code.trim()
            );

            String wxRes = restTemplate.getForObject(wxApiUrl, String.class);
            Map<String, Object> wxMap = objectMapper.readValue(wxRes, new TypeReference<Map<String, Object>>() {});

            Integer errCode = (Integer) wxMap.get("errcode");
            if (errCode != null && errCode != 0) {
                return null;
            }

            return (String) wxMap.get("openid");
        } catch (Exception e) {
            e.printStackTrace();
            return null;
        }
    }
}
