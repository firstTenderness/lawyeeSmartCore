package com.dream.lawyeeSmartCore.exception;


import com.dream.lawyeeSmartCore.pojo.Result;
import org.springframework.util.StringUtils;
import org.springframework.web.bind.annotation.ExceptionHandler;
import org.springframework.web.bind.annotation.RestControllerAdvice;

//全局异常处理
@RestControllerAdvice
public class GlobalExceptionHandler {
    //处理所有异常
    @ExceptionHandler(Exception.class)
    public Result handExcption(Exception e){
        e.printStackTrace();
        return Result.error(StringUtils.hasLength(e.getMessage())?e.getMessage():"未被处理的异常");
    }
}
