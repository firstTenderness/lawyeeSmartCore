// 更新API调用封装

/**
 * 调用更新API
 * @param {string} path - API路径
 * @param {string} method - 请求方法，默认为GET
 * @param {object} data - 请求数据
 * @returns {Promise<object>} - 响应结果
 */
export async function callApi(path, method = 'GET', data = {}) {
    try {
        const res = await uniCloud.callFunction({
            name: 'apiProxy',
            data: { path, method, data }
        });
        

        
        if (res.result.success) {
            return res.result.data;
        } else {
            throw new Error(res.result.errMsg || 'API调用失败');
        }
    } catch (error) {
        console.error('Cloud API Error:', error);
        throw error;
    }
}

/**
 * 上传文件到更新API代理
 * @param {string} filePath - 本地文件路径
 * @param {string} url - 上传接口路径
 * @param {object} formData - 表单数据
 * @returns {Promise<object>} - 响应结果
 */
export async function uploadFile(filePath, url, formData = {}) {
    try {
       
        // 对于文件上传，我们直接使用uni.uploadFile
        // 因为云函数代理可能不支持文件上传的二进制数据
        
        // 通过云函数获取上传URL，避免硬编码服务器IP
        const res = await uniCloud.callFunction({
            name: 'apiProxy',
            data: { action: 'getUploadUrl', url: url }
        });
        
        if (!res.result.success) {
            throw new Error(res.result.errMsg || '获取上传URL失败');
        }
        
        const uploadUrl = res.result.data.uploadUrl;
        
        
        // 根据接口路径选择正确的文件参数名
        let fileName = 'file';
        if (url === '/chat/image') {
            fileName = 'images';
        }
        
        const uploadRes = await uni.uploadFile({
            url: uploadUrl,
            filePath: filePath,
            name: fileName,
            formData: formData,
            header: {
                'Content-Type': 'multipart/form-data'
            }
        });
        
        
        if (uploadRes.statusCode === 200) {
            try {
                return JSON.parse(uploadRes.data);
            } catch (e) {
                console.error('Error parsing upload response:', e);
                return uploadRes.data;
            }
        } else {
            throw new Error(`上传失败，状态码: ${uploadRes.statusCode}，响应: ${uploadRes.data}`);
        }
    } catch (error) {
        console.error('Upload Error:', error);
        throw error;
    }
}