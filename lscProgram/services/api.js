// API服务层，统一管理所有API请求

// 后端API基础地址
const API_BASE_URL = 'http://139.129.49.78:8080';

// 智能体服务基础地址
const AGENT_BASE_URL = 'http://139.129.49.78:8000';

// API地址配置
const API = {
  // 用户相关
  user: {
    login: `${API_BASE_URL}/user/login`,
    register: `${API_BASE_URL}/user/register`,
    uploadAvatar: `${API_BASE_URL}/user/upload/avatar`
  },
  
  // 聊天相关
  chat: {
    send: `${AGENT_BASE_URL}/chat`,
    uploadImage: `${AGENT_BASE_URL}/chat/image`,
    saveHistory: `${API_BASE_URL}/api/chat/history/save`,
    getHistory: `${API_BASE_URL}/api/chat/history/list`
  },
  
  // 证据相关
  evidence: {
    upload: `${API_BASE_URL}/api/evidence/upload`,
    list: `${API_BASE_URL}/api/evidence/list`,
    delete: `${API_BASE_URL}/api/evidence/delete`
  }
};

export default API;