<template>

	<title-bar title="法意智核"></title-bar>
	<view class="global-bg">
		<view class="ai-lawyer-page">
			<view class="card">
				<view class="card-header">
					<image class="avatar" src="https://lsc-program.oss-cn-beijing.aliyuncs.com/static/home/robot.png" mode="widthFix"></image>
					<view class="title">AI法律助手</view> 		
				</view>
				<view class="greeting">
					Hi~，我是你的AI公益律师——法意智核，<br>
					帮你守住每一份应得的权益。
				</view>
				<view class="hint">猜你想问</view>
			</view>
			
			<view class="issue-tab">
				<view class="issue" v-for="(item,index) in item" :key="index" :id="index" @click="handleQuickQuestion(item)">
					
						<view class="text">
							{{item}}
						</view>
						<image src="https://lsc-program.oss-cn-beijing.aliyuncs.com/static/home/Chevrons right.png" mode="widthFix"></image>
					
				</view>
			</view> 		
		</view>
		<view class="chat" v-if="chatList.length > 0">
			<view v-for="(msg, index) in chatList" :key="index">
				<!-- 用户消息 -->
					<view class="user" v-if="msg.type === 'user'">
						<view class="text">{{msg.content}}</view>
						<image :src="userAvatar" mode="widthFix"></image>
					</view>
				<!-- AI消息（含loading状态） -->
				<view class="ai" v-else>
					<image src="https://lsc-program.oss-cn-beijing.aliyuncs.com/static/my/head.png" mode="widthFix"></image>
					<view class="text">
						<template v-if="msg.loading">
							<view class="loading">
								<view class="dot"></view>
								<view class="dot"></view>
								<view class="dot"></view>
							</view>
						</template>
						<view v-else v-html="msg.richContent"></view>
					</view>
				</view>
			</view>
		</view>
	</view>
	<view class="input-box">
		<image src="https://lsc-program.oss-cn-beijing.aliyuncs.com/static/home/Mic.png" mode="widthFix"></image>
		<input 
		  type="text" 
		  placeholder="请输入你的法律问题..." 
		  placeholder-class="input-placeholder"
		  v-model="inputValue"
		  @confirm="sendQuestion" 
		/>
		<view class="submit-btn" :style="{'--b' : btnStyle[0],'--o':btnStyle[1]}" @click="sendQuestion">
			{{ isLoading ? '发送中...' : '发送' }}
		</view>
		
	</view>
</template>

<script>
	// 正确导入marked库的ESM版本
	import { marked } from 'marked';
	// 导入highlight.js用于代码高亮
	import hljs from 'highlight.js';
	// 导入代码高亮样式
	import 'highlight.js/styles/github.css';
	// 导入API服务
	import API from '../../services/api';
	
	// 配置marked库
	marked.setOptions({
		breaks: true, // 换行符转为 <br>
		gfm: true, // 支持 GitHub 风格 Markdown
		tables: true, // 支持表格
		headerIds: false, // 不自动给标题加 id
		// 配置代码高亮
		highlight: function(code, lang) {
			if (lang && hljs.getLanguage(lang)) {
				try {
					return hljs.highlight(code, { language: lang }).value;
				} catch (__) {}
			}
			return ''; // 使用默认的转义
		}
	});
		export default {
		data() {
				return {
					item:[
						"只有微信聊天记录能当证据吗",
						"合同里写自愿放弃社保，能签吗",
						"老板方言说扣我工钱，我能维权吗"
					],
					btnStyle:[
							"46px",
							"1"
						],
					inputValue: "",
					isLoading: false ,// 加载状态
					loginStatus: false, // 登录状态
					chatList:[],
					userAvatar: 'https://lsc-program.oss-cn-beijing.aliyuncs.com/static/my/head.png' // 用户头像
				};
			},
		onLoad() {
			// 页面加载时检查登录状态和更新用户头像
			const userInfo = uni.getStorageSync('userInfo');
			this.loginStatus = !!userInfo && userInfo.islogin;
			this.userAvatar = userInfo && userInfo.avatar ? userInfo.avatar : 'https://lsc-program.oss-cn-beijing.aliyuncs.com/static/my/head.png';
		},
		onShow() {
			// 每次页面显示时检查登录状态和更新用户头像
			const userInfo = uni.getStorageSync('userInfo');
			this.loginStatus = !!userInfo && userInfo.islogin;
			this.userAvatar = userInfo && userInfo.avatar ? userInfo.avatar : 'https://lsc-program.oss-cn-beijing.aliyuncs.com/static/my/head.png';
			
			// 检查是否有图片需要上传
			const tempImagePath = uni.getStorageSync('tempImagePath');
			if (tempImagePath) {
				
				// 调用上传图片方法
				this.uploadImage(tempImagePath);
				// 上传完成后清除临时存储
				uni.removeStorageSync('tempImagePath');
			}
			
			// 检查是否有临时问题需要处理
			const tempQuestion = uni.getStorageSync('tempQuestion');
			const tempSessionId = uni.getStorageSync('tempSessionId');
			if (tempQuestion && tempSessionId) {
				
				// 存储会话ID
				uni.setStorageSync('currentSessionId', tempSessionId);
				// 清除临时存储
				uni.removeStorageSync('tempQuestion');
				uni.removeStorageSync('tempSessionId');
				// 清空当前聊天列表
				this.chatList = [];
				// 从历史记录中获取对应的回答
				const records = uni.getStorageSync('chatRecords') || [];
				const record = records.find(r => r.sessionId === tempSessionId);
				if (record) {
					// 添加用户消息
					this.chatList.push({
						type: 'user',
						content: tempQuestion,
						richContent: tempQuestion
					});
					// 添加AI消息
					this.chatList.push({
						type: 'ai',
						content: record.answer,
						richContent: this.convertMarkdownToHtml(record.answer),
						loading: false
					});
					
					// 同步历史对话到智能体记忆系统
					this.syncHistoryToAgent(tempQuestion, record.answer, tempSessionId);
				} else {
					// 如果没有找到记录，只添加用户消息
					this.chatList.push({
						type: 'user',
						content: tempQuestion,
						richContent: tempQuestion
					});
				}
				// 滚动到最新消息
				this.$nextTick(() => {
					uni.pageScrollTo({
						scrollTop: 99999,
						duration: 300
					});
				});
			}
		},
		methods: {
			// 快速提问（点击猜你想问选项）
			handleQuickQuestion(question) {
				// 检查登录状态
				if (!this.loginStatus) {
					uni.showToast({
					    title: '请先登录后再使用对话功能',
					    icon: 'none',
					    duration: 2000 // 让提示框显示2秒
					  });
					  // 延迟2秒后再跳转，确保用户能看到提示
					  setTimeout(() => {
					    uni.switchTab({ url: '/pages/my/my' });
					  }, 2000);
					return;
				}
				this.inputValue = question;
				this.sendQuestion();
			},
					
				// 发送问题到API
			async sendQuestion() {
				// 检查登录状态
				if (!this.loginStatus) {
					uni.showToast({
					    title: '请先登录后再使用对话功能',
					    icon: 'none',
					    duration: 2000 // 让提示框显示2秒
					  });
					  // 延迟2秒后再跳转，确保用户能看到提示
					  setTimeout(() => {
					    uni.switchTab({ url: '/pages/my/my' });
					  }, 2000);
					return;
				}
				const question = this.inputValue.trim();
				if (!question) {
					uni.showToast({ title: "请输入你的法律问题", icon: "none" });
					return;
				}
				
				if (this.isLoading) return;
				
				// 1. 添加用户消息到聊天列表
				this.chatList.push({
					type: 'user',
					content: question,
					richContent: question
				});
				this.inputValue = "";
				this.btnStyle[0]="66px"
				this.btnStyle[1]="0.6"
				this.isLoading = true;
				
				// 2. 添加AI加载中消息
				this.chatList.push({
					type: 'ai',
					content: '', // 初始内容为空
					loading: true
				});
				const loadingMsgIndex = this.chatList.length;
				
				// 3. 滚动到最新消息
				this.$nextTick(() => {
					uni.pageScrollTo({
						scrollTop: 99999,
						duration: 300
					});
				});
				
				try {
					// 构建请求数据
					const reqData = {
						user_input: question,
						user_id: (uni.getStorageSync('userInfo')?.userId || "anonymous_user").toString(),
						stream: false // 保持false，先获取完整结果
					};
					
					// 只有当currentSessionId存在时才添加session_id字段
					const currentSessionId = uni.getStorageSync('currentSessionId');
					if (currentSessionId) {
						reqData.session_id = currentSessionId;
					}
					
					// 发送请求获取完整响应
					const res = await uni.request({
						url: API.chat.send,
						method: 'POST',
						header: {
							'Content-Type': 'application/json'
						},
						data: reqData
					});
					
					
					// 处理API响应
					if (res.statusCode === 200) {
						const resData = res.data;
						if (resData.response) {
							// API返回的格式应该是 { response: "回复内容" }
							const answer = resData.response || "暂无相关法律解答";
							// 使用simulateStreamOutput方法实现流式输出
							await this.simulateStreamOutput(loadingMsgIndex - 1, answer);
							
							// 保存聊天历史
							const userInfo = uni.getStorageSync('userInfo');
							
						
							if (userInfo && userInfo.userId) {
							
								try {
									const saveRes = await uni.request({
										url: `${API.chat.saveHistory}?userId=${userInfo.userId}&question=${encodeURIComponent(question)}&answer=${encodeURIComponent(answer)}`,
										method: 'POST'
									});
									// 保存到本地存储，方便历史记录跳转时使用
									const currentSessionId = uni.getStorageSync('currentSessionId');
									if (currentSessionId) {
										const chatRecords = uni.getStorageSync('chatRecords') || [];
										// 检查是否已存在该会话的记录
										const existingIndex = chatRecords.findIndex(r => r.sessionId === currentSessionId);
										if (existingIndex >= 0) {
											// 更新现有记录
											chatRecords[existingIndex] = {
												sessionId: currentSessionId,
												question: question,
												answer: answer
											};
										} else {
											// 添加新记录
											chatRecords.push({
												sessionId: currentSessionId,
												question: question,
												answer: answer
											});
										}
										// 保存到本地存储
										uni.setStorageSync('chatRecords', chatRecords);
									}
								} catch (saveError) {
									console.error("保存聊天历史失败:", saveError);
								}
							} else {
								console.log('用户信息不完整，跳过保存聊天历史');
							}
						} else {
							// 请求失败，直接显示错误信息
							const errorMsg = this.convertMarkdownToHtml(`请求失败，请稍后再试`);
							this.$set(this.chatList, loadingMsgIndex - 1, {
								type: 'ai',
								content: `请求失败，请稍后再试`,
								richContent: errorMsg,
								loading: false
							});
						}
					} else {
						// 请求失败，直接显示错误信息
						const errorMsg = this.convertMarkdownToHtml(`请求失败，请稍后再试（错误码：${res.statusCode}）`);
						this.$set(this.chatList, loadingMsgIndex - 1, {
							type: 'ai',
							content: `请求失败，请稍后再试（错误码：${res.statusCode}）`,
							richContent: errorMsg,
							loading: false
						});
					}
				} catch (error) {
					console.error("API请求失败:", error);
					// 网络异常，直接显示错误信息
					const networkErrorMsg = "网络异常，无法获取回复";
					this.$set(this.chatList, loadingMsgIndex - 1, {
						type: 'ai',
						content: networkErrorMsg,
						richContent: networkErrorMsg,
						loading: false
					});
				} finally {
					this.btnStyle[0]="46px"
					this.btnStyle[1]="1"
					this.isLoading = false;
					
					// 再次滚动到最新消息
					this.$nextTick(() => {
						uni.pageScrollTo({
							scrollTop: 99999,
							duration: 300
						});
					});
				}
			},
			// 使用marked库实现业内标准的Markdown转换
			convertMarkdownToHtml(markdown) {
				if (!markdown) return '';
				
				// 1. 使用marked库转换Markdown为HTML
				let html = marked.parse(markdown);
				
				// 2. 添加业内通用的GitHub风格样式
				const style = `
					  .markdown-body {
					    font-size: 14px;
					    line-height: 1.8;
					    color: #24292e;
					    padding: 0 4px;
					  }
					  /* 段落：增加上下间距 */
					  .markdown-body p {
					    margin: 18px 0;
					    line-height: 2.0;
					  }
					  /* 标题：增加与下方内容的间距 */
					  .markdown-body h1 {
					    font-size: 24px;
					    font-weight: 600;
					    margin: 30px 0 20px;
					    padding-bottom: 0.3em;
					    border-bottom: 1px solid #eaecef;
					  }
					  .markdown-body h2 {
					    font-size: 20px;
					    font-weight: 600;
					    margin: 26px 0 16px;
					    padding-bottom: 0.3em;
					    border-bottom: 1px solid #eaecef;
					  }
					  .markdown-body h3 {
					    font-size: 18px;
					    font-weight: 600;
					    margin: 22px 0 12px;
					  }
					  /* 列表：增加整体和列表项的间距 */
					  .markdown-body ul, .markdown-body ol {
					    margin: 20px 0;
					    padding-left: 2.5em;
					  }
					  .markdown-body li {
					    margin: 12px 0;
					    line-height: 2.0;
					  }
					  /* 其他元素保持原有优化 */
					  .markdown-body a {
					    color: #0366d6;
					    text-decoration: none;
					    border-bottom: 1px solid #d1d5da;
					  }
					  .markdown-body blockquote {
					    padding: 0 1em;
					    color: #6a737d;
					    border-left: 3px solid #dfe2e5;
					    margin: 20px 0;
					  }
					  .markdown-body pre {
					    background-color: #f6f8fa;
					    border-radius: 6px;
					    padding: 16px;
					    margin: 20px 0;
					    overflow-x: auto;
					    font-size: 13px;
					  }
					  .markdown-body code {
					    background-color: #f6f8fa;
					    border-radius: 3px;
					    padding: 2px 4px;
					    font-size: 13px;
					  }
					`;
					
					// 3. 组合HTML和样式，返回最终结果
					return `<div class="markdown-body">${html}</div>`;
			},
			// 模拟流式输出，逐字显示AI回复
			simulateStreamOutput(msgIndex, fullText) {
				return new Promise(resolve => {
					// 初始化消息内容
					this.$set(this.chatList[msgIndex], 'content', '');
					this.$set(this.chatList[msgIndex], 'richContent', '');
					this.$set(this.chatList[msgIndex], 'loading', false);
					
					let index = 0;
					const charCount = fullText.length;
					const delay = 30; // 每个字符的延迟时间（毫秒）
					
					// 定义逐字输出函数
					const typeNextChar = () => {
						if (index < charCount) {
							// 逐字添加到消息内容
							const currentContent = this.chatList[msgIndex].content;
							const nextContent = currentContent + fullText.charAt(index);
							// 先更新content，存储原始Markdown
							this.$set(this.chatList[msgIndex], 'content', nextContent);
							
							// 为了确保Markdown转换的正确性，我们可以使用一种更简单的方式
							// 直接将当前的Markdown转换为HTML，然后更新richContent
							try {
								const htmlContent = this.convertMarkdownToHtml(nextContent);
								this.$set(this.chatList[msgIndex], 'richContent', htmlContent);
							} catch (e) {
								// 如果转换失败，使用原始文本
								this.$set(this.chatList[msgIndex], 'richContent', nextContent);
							}
							index++;
							
							// 每输出几个字符就滚动一次，确保最新内容可见
							if (index % 5 === 0) {
								this.$nextTick(() => {
									uni.pageScrollTo({
										scrollTop: 99999,
										duration: 100
									});
								});
							}
							
							// 继续下一个字符
							setTimeout(typeNextChar, delay);
						} else {
							// 输出完成，滚动到底部
							this.$nextTick(() => {
								uni.pageScrollTo({
									scrollTop: 99999,
									duration: 300
								});
							});
							resolve();
						}
					};
					
					// 开始逐字输出
					typeNextChar();
				});
			},
			// 同步历史对话到智能体记忆系统
			syncHistoryToAgent(question, answer, sessionId) {
				// 构建请求数据
				const reqData = {
					user_input: question,
					user_id: (uni.getStorageSync('userInfo')?.userId || "anonymous_user").toString(),
					session_id: sessionId,
					stream: false
				};
				
				// 发送请求到智能体的API，触发记忆系统更新
				try {
					const res =  uni.request({
						url: API.chat.send,
						method: 'POST',
						header: {
							'Content-Type': 'application/json'
						},
						data: reqData
					});
				} catch (err) {
					console.error('同步历史对话到智能体记忆系统失败:', err);
				}
			},
			// 上传图片到API
			async uploadImage(imagePath) {
				if (!this.loginStatus) {
					uni.showToast({
						title: '请先登录后再使用图片上传功能',
						icon: 'none',
						duration: 2000
					});
					setTimeout(() => {
						uni.switchTab({ url: '/pages/my/my' });
					}, 2000);
					return;
				}
				
				this.btnStyle[0]="66px"
				this.btnStyle[1]="0.6"
				this.isLoading = true;
				
				// 添加用户消息：扫描文件
				this.chatList.push({
					type: 'user',
					content: '扫描文件',
					richContent: '扫描文件'
				});
				
				// 添加AI加载中消息
				this.chatList.push({
					type: 'ai',
					content: '',
					loading: true
				});
				const loadingMsgIndex = this.chatList.length;
				
				// 滚动到最新消息
				this.$nextTick(() => {
					uni.pageScrollTo({
						scrollTop: 99999,
						duration: 300
					});
				});
				
				try {
					// 直接使用uni.uploadFile上传图片
					const uploadRes = await uni.uploadFile({
						url: API.chat.uploadImage,
						filePath: imagePath,
						name: 'images',
						formData: {
							text: '总结，简单的回复图片内容，发现漏洞点及时指出给用户',
							stream: "false"
						}
					});
					
					if (uploadRes.statusCode === 200) {
						const resultData = JSON.parse(uploadRes.data);
						if (resultData.response) {
							// 使用simulateStreamOutput方法实现流式输出
							this.simulateStreamOutput(loadingMsgIndex - 1, resultData.response);
						} else {
							const errorMsg = this.convertMarkdownToHtml('请求失败，无响应数据');
							this.$set(this.chatList, loadingMsgIndex - 1, {
								type: 'ai',
								content: '请求失败，无响应数据',
								richContent: errorMsg,
								loading: false
							});
						}
					} else {
						throw new Error(`Upload Error ${uploadRes.statusCode}`);
					}
				} catch (error) {
					console.error('上传失败:', error);
					const errorMsg = this.convertMarkdownToHtml(`上传失败，请稍后再试（错误：${error.message}）`);
					this.$set(this.chatList, loadingMsgIndex - 1, {
						type: 'ai',
						content: `上传失败，请稍后再试（错误：${error.message}）`,
						richContent: errorMsg,
						loading: false
					});
				} finally {
					this.btnStyle[0]="46px"
					this.btnStyle[1]="1"
					this.isLoading = false;
					
					// 再次滚动到最新消息
					this.$nextTick(() => {
						uni.pageScrollTo({
							scrollTop: 99999,
							duration: 300
						});
					});
				}
			}
		}
	}
</script>

<style lang="scss" scoped>

	page{
		/* 微信小程序默认滚动机制 */
		/* 确保页面高度等于视口高度 */
		height: 100vh;
		/* 禁用页面滚动，让内容容器处理滚动 */
		overflow: hidden;
		background-color: #D7FAFF;
	}
	.global-bg{
		background: linear-gradient(0deg, #D7FAFF 20%, #FFFFFF 50%,#D7FAFF 80%);
		background-attachment: none;
		/* 确保背景渐变充满整个视口 */
		min-height: 80vh;
		height: auto;
		width: 100%;
		/* 为底部固定输入框留出空间 */
		padding-bottom: 40px;
		box-sizing: border-box;
		margin: 0;
		padding-top: 0;
		/* 让内容容器处理滚动 */
		overflow-y: auto;
		/* 禁用弹性滚动效果 */
		-webkit-overflow-scrolling: auto;
	}
	/* 重置聊天容器样式，确保不会产生额外高度 */
	.chat{
		width: 100%;
		padding: 10px;
		margin-top: 10px;
		box-sizing: border-box;
		/* 移除所有可能导致额外高度的样式 */
		height: auto;
		min-height: 0;
		max-height: none;
	}
	/* 重置issue-tab样式，确保不会产生额外高度 */
	.issue-tab{
		/* 确保容器高度自适应内容 */
		height: auto;
		min-height: 0;
		max-height: none;
	}
	/* 重置ai-lawyer-page样式，确保不会产生额外高度 */
	.ai-lawyer-page{
		/* 确保容器高度自适应内容 */
		height: auto;
		min-height: 0;
		max-height: none;
	}
	
	
	.ai-lawyer-page{
		display: flex;
		justify-content: center;
		flex-wrap: wrap;
	}
	// 信息卡样式
	.card{
		width: 325px;
		height: 122px;
		padding-top: 10px;
		margin-top: 22px;
		border-radius: 12px;
		
		background:linear-gradient(0deg, #1890ff -400%,#fff 70%, #fff 100%) ;
		box-shadow: 0px 0px 11px -4px #00000099;
		display: flex;
		flex-wrap: wrap;
		justify-content: center;
		
	}
	
	.card-header{
		height: 32px;
		
		display: flex;
		align-items: center;
	}
	
	.card .card-header image{
		width: 33px;
		height: auto;
		/* 添加圆角效果，使其成为圆形 */
		border-radius: 50%;
	}
	
	.card .card-header .title{
		font-size: 16px;
		font-weight: 800;
		
	}
	
	.card .hint{
		margin-right: auto;
		margin-left: 8px;
		
		width: 84px;
		height: 24px;
		border-radius: 12px;
		
		font-size: 13px;
		line-height: 24px;
		text-align: center;
		
		color:#fff;
		background-color: #6FCFDF;
	}
	
	// 猜你想问信息样式
	
	
	.issue {
		width: 292px;
		height: 34px;
		margin-top: 12px;
		padding: 0 4px 0 14px;
		border-radius: 12px;
		box-shadow: 0 0 5px -3px #00000099;
		
		display: flex;
		align-items: center;
		justify-content: center;
		
		background-color: #efffff;
		box-sizing: border-box;
	}
	
	.issue .text {
		font-size: 14px;
		margin-right: auto;
	}
	.issue image{
		width: 16px;
		height: auto;
	}
	
	.issue:hover{
		background-color: #e0ffff;
	}
	
	// 输入框
	.input-box {
	  position: fixed;
	  bottom: 0;
	  left: 0;
	  right: 0;
	  
	  margin: 0 8px 6px 8px;
	  padding: 15rpx 20rpx;
	  
	  background: #fff;
	  display: flex;
	  align-items: center;
	  // gap: 15rpx;
	  border-top: 1px solid #f0f8ff;
	  border-radius: 12px;
	  
	  z-index: 999;
	  box-sizing: border-box;
	  
	  height: 40px;
	  // width: 360px;
	  box-shadow: 0px 0px 20px -10px #000;
	}
	
	.input-box image{
		width: 20px;
		margin:0 7px 0 7px;
	}
	
	.input-box input {
	  flex: 1;
	  height: 80rpx;
	  padding: 0 20rpx;
	  // background: #ffffff;
	  border-radius: 40rpx;
	  font-size: 28rpx;
	  color: #333;
	  border: none;
	  outline: none;
	}
	// 输入框提示文字样式
	.input-placeholder {
	  color: #999;
	}
	// 发送按钮样式
	.submit-btn {
		opacity: var(--o);
		width: var(--b);
		height: 29px;
		line-height: 29px;
		text-align: center;
		background: #6FD0E0;
		color: #fff;
		font-size: 14px;
		font-weight: 600;
		border-radius: 40px;
	}
	
	.chat{
		width: 100%;
		padding: 10px;
		margin-top: 20px;
		box-sizing: border-box;
	}
	
	/* AI消息容器：头像在左，消息在右 */
	.chat .ai {
		display: flex;
		flex-direction: row;
		justify-content: flex-start;
		align-items: flex-start;
		padding-bottom: 15px;
		width: 100%;
		box-sizing: border-box;
	}
	

	
	.chat .ai,
	.chat .user{
		display: flex;
		justify-content: flex-end;
		align-items: flex-start;
		padding-bottom: 15px;
		width: 100%;
		box-sizing: border-box;
	}
	
	/* 头像样式 */
	.chat image {
		width: 36px;
		height: auto;
		margin: 5px;
		flex-shrink: 0;
		/* 确保头像不参与flex分配，保持固定大小 */
		flex-grow: 0;
		flex-basis: auto;
		/* 添加圆角效果，使其成为圆形 */
		border-radius: 50%;
	}
	
	/* AI消息气泡 */
	.chat .ai .text {
		background-color: #E6F7FF;
		border: 1px solid #6FD0E0;
		border-radius: 12px;
		padding: 10px;
		max-width: 80%;
		word-wrap: break-word;
		word-break: break-all;
		box-sizing: border-box;
		/* 确保AI消息气泡在左侧 */
		margin-right: auto;
		margin-left: 10px;
		/* 确保AI消息气泡在头像右侧 */

	}

	
	/* 用户消息气泡 */
	.chat .user .text {
		
		background-color: #E6F7FF;
		border: 1px solid #6FD0E0;
		border-radius: 12px;
		padding: 10px;
		max-width: 80%;
		word-wrap: break-word;
		word-break: break-all;
		box-sizing: border-box;
		/* 确保用户消息气泡靠右对齐 */
		/* 调整margin，确保与头像的间距合适 */
		margin-right: 10px;
	}
	/* 调整用户头像的位置 */
	.chat .user image {
		/* 确保用户头像在右侧 */
		margin-right: 0;
	}
	
	/* 加载动画样式 */
	.loading {
		display: flex;
		align-items: center;
		justify-content: center;
		height: 100%;
	}
	.loading .dot {
		width: 10rpx;
		height: 10rpx;
		border-radius: 50%;
		background-color: #666;
		margin: 0 4rpx;
		animation: bounce 1.4s infinite ease-in-out both;
	}
	.loading .dot:nth-child(1) { animation-delay: -0.32s; }
	.loading .dot:nth-child(2) { animation-delay: -0.16s; }
	@keyframes bounce {
		0%, 80%, 100% { transform: scale(0); }
		40% { transform: scale(1); }
	}
</style>
