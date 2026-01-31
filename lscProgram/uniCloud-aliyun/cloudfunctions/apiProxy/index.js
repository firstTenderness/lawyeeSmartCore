'use strict';

exports.main = async (event, context) => {
    
    try {
        // 这里替换成你阿里云宝塔后端的真实地址
        const baseUrl = 'http://139.129.49.78';
        
        // 处理获取上传URL的请求
        if (event.action === 'getUploadUrl') {
            const { url } = event;
            if (!url) {
                return { success: false, errMsg: '缺少URL参数' };
            }
            
            // 根据路径判断使用哪个端口
            let uploadUrl = baseUrl;
            if (url.startsWith('/user/') || (url.startsWith('/api/') && !url.startsWith('/api/chat/')) || url.startsWith('/api/chat/history/')) {
                uploadUrl += ':8080';
            } else if (url === '/chat' || url.startsWith('/chat/') || url.startsWith('/api/chat/')) {
                uploadUrl += ':8000';
            }
            uploadUrl += url;
            
            return { success: true, data: { uploadUrl } };
        }
        
        // 根据路径判断使用哪个端口
        let fullUrl = baseUrl;
        if (event.path.startsWith('/user/') || (event.path.startsWith('/api/') && !event.path.startsWith('/api/chat/')) || event.path.startsWith('/api/chat/history/')) {
            fullUrl += ':8080';
        } else if (event.path === '/chat' || event.path.startsWith('/chat/') || (event.path.startsWith('/api/chat/') && !event.path.startsWith('/api/chat/history/'))) {
            fullUrl += ':8000';
        }
        fullUrl += event.path;
        
  
        
        // 构建请求选项
        const requestOptions = {
            method: event.method || 'GET',
            data: event.data,
            dataType: 'json',
            timeout: 10000
        };
        
        // 根据接口类型选择数据格式
        // /user/login、/chat 和 /api/chat/ 接口（除了历史记录相关）使用 JSON 格式
        if(event.path === '/user/login' || event.path === '/chat' || event.path.startsWith('/chat/') || (event.path.startsWith('/api/chat/') && !event.path.startsWith('/api/chat/history/'))) {
            requestOptions.header = {
                'Content-Type': 'application/json'
            };
            requestOptions.contentType = 'json';
        } else if (event.path === '/user/register' || event.path.startsWith('/api/chat/history/') || event.path === '/api/evidence/delete') {
            // 使用 @RequestParam 接收参数的接口，使用表单数据格式
            requestOptions.header = {
                'Content-Type': 'application/x-www-form-urlencoded'
            };
            requestOptions.contentType = 'form';
        } else {
            // 其他接口默认使用 JSON 格式
            requestOptions.header = {
                'Content-Type': 'application/json'
            };
            requestOptions.contentType = 'json';
        }
                
        // 使用uniCloud内置的httpclient
        const res = await uniCloud.httpclient.request(fullUrl, requestOptions);
        

        
        if (res.status === 200) {
            return { success: true, data: res.data };
        } else {
            return { success: false, errMsg: `HTTP Error ${res.status}`, data: res.data };
        }
        
    } catch (err) {
        console.error('Error:', err);
        return { success: false, errMsg: err.message };
    }
};