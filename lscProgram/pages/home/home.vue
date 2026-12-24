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
							<view class="text" v-if="!msg.isAudio">
								{{msg.content}}
							</view>
							<view class="audio-message" v-else>
								<view class="audio-wave" v-if="msg.isPlaying">
									<view class="wave-bar" v-for="n in 5" :key="n" :style="{ animationDelay: n * 0.1 + 's' }"></view>
								</view>
								<view class="audio-info" :class="{ 'audio-info-no-wave': !msg.isPlaying }">
									<view class="audio-label">语音消息</view>
									<view class="audio-duration">{{msg.duration}}"</view>
								</view>
								<view class="play-btn" @click="playAudio(msg.audioPath)">
									{{ msg.isPlaying ? '暂停' : '播放' }}
								</view>
							</view>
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
	<view class="input-box" :style="{ height: inputBoxHeight }">
			<view class="mic-btn" @click="toggleRecording" :class="{ 'recording': isRecording }">
				<image v-if="!isRecording" src="https://lsc-program.oss-cn-beijing.aliyuncs.com/static/home/Mic.png" mode="widthFix"></image>
				<view v-else class="stop-recording">X</view>
			</view>
			<textarea
				id="textarea"
				placeholder="请输入你的法律问题..."
				placeholder-class="input-placeholder"
				v-model="inputValue"
				@confirm="sendQuestion"
				@input="handleInput"
				@linechange="handleLineChange"
				ref="textarea"
				:auto-height="true"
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
					userAvatar: 'https://lsc-program.oss-cn-beijing.aliyuncs.com/static/my/head.png', // 用户头像
					isRecording: false, // 是否正在录音
					recorderManager: null, // 录音管理器
					audioPath: '', // 录音文件路径
					isPlaying: false, // 是否正在播放录音
					currentAudioInstance: null ,// 当前播放的音频实例
					inputBoxHeight: '36px', // 输入框容器高度
				};
			},
		onLoad() {
			// 页面加载时检查登录状态和更新用户头像
			const userInfo = uni.getStorageSync('userInfo');
			this.loginStatus = !!userInfo && userInfo.islogin;
			this.userAvatar = userInfo && userInfo.avatar ? userInfo.avatar : 'https://lsc-program.oss-cn-beijing.aliyuncs.com/static/my/head.png';
			
			// 初始化录音管理器
			this.recorderManager = uni.getRecorderManager();
			
			// 监听录音开始事件
			
			// 监听录音错误事件
			this.recorderManager.onError((res) => {
				console.error('录音错误:', res);
				this.isRecording = false;
				uni.showToast({ title: '录音失败', icon: 'none' });
			});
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
			
			// 检查是否有临时音频需要处理
			const tempAudioPath = uni.getStorageSync('tempAudioPath');
			const tempAudioDuration = uni.getStorageSync('tempAudioDuration');
			if (tempAudioPath && tempAudioDuration) {
					this.chatList.push({
						type: 'user',
						content: "方言理解",
						richContent: tempQuestion
					});
				// 滚动到最新消息
				this.$nextTick(() => {
					uni.pageScrollTo({
						scrollTop: 99999,
						duration: 300
					});
				});
				// 调用发送音频到API的方法
				console.log(1);
				this.sendAudioToApi(tempAudioPath, tempAudioDuration, true); // 标记为来自tools的音频
				// 处理完成后清除临时存储
				uni.removeStorageSync('tempAudioPath');
				uni.removeStorageSync('tempAudioDuration');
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
				this.sendQuestion(true);
			},
			async sendQuestion(skipLoadingCheck = false) {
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
				
				if (this.isLoading && !skipLoadingCheck) return;
				
				
				// 1. 添加用户消息到聊天列表
				if (skipLoadingCheck) { 
					console.log(111);
					this.chatList.push({
						type: 'user',
						content: question,
						richContent: question
					});
				}
				
				this.inputValue = "";
				this.btnStyle[0]="66px";
				this.btnStyle[1]="0.6";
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
					
					
					console.log(res);
					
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
				// 发送问题到API
			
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
						},
			// 切换录音状态
			toggleRecording() {
				if (!this.loginStatus) {
					uni.showToast({
						title: '请先登录后再使用录音功能',
						icon: 'none',
						duration: 2000
					});
					setTimeout(() => {
						uni.switchTab({ url: '/pages/my/my' });
					}, 2000);
					return;
				}
				
				if (this.isRecording) {
					this.stopRecording();
				} else {
					this.startRecording();
				}
			},
			// 开始录音
			startRecording() {
				const options = {
					duration: 60000, // 最长录音时间60秒
					sampleRate: 16000, // 16kHz
					numberOfChannels: 1, // 单声道
					encodeBitRate: 96000, // 96kbps
					format: 'wav', // 使用WAV格式
					frameSize: 50
				};
				
				this.recorderManager.start(options);
				this.isRecording = true;
				uni.showToast({ title: '开始录音', icon: 'none' });
			},
			// 停止录音
			stopRecording() {
				this.recorderManager.stop();
				this.isRecording = false;
				
				// 监听录音停止事件
				this.recorderManager.onStop((res) => {
					if (res.tempFilePath) {
						this.audioPath = res.tempFilePath;
						const duration = Math.round(res.duration / 1000);
						this.sendAudioMessage(res.tempFilePath, duration);
					} else {
						uni.showToast({ title: '录音失败', icon: 'none' });
					}
				});
			},
			// 发送音频消息
			sendAudioMessage(audioPath, duration) {
				// 添加用户音频消息到聊天列表
				const audioMsg = {
					type: 'user',
					isAudio: true,
					audioPath: audioPath,
					duration: duration,
					content: '语音消息',
					richContent: '语音消息',
					isPlaying: false
				};
				
				this.chatList.push(audioMsg);
				
				// 滚动到最新消息
				this.$nextTick(() => {
					uni.pageScrollTo({
						scrollTop: 99999,
						duration: 300
					});
				});
				
				// 调用API发送音频消息
				this.sendAudioToApi(audioPath, duration);
			},
			// 发送音频到API
			async sendAudioToApi(audioPath, duration, isFromTools = false) {
				this.isLoading = true;
				
				// 直接处理音频识别，不显示加载消息
				const loadingMsgIndex = this.chatList.length;
				
				try {
					// 上传音频文件到lscAgent服务进行识别
					const uploadRes = await uni.uploadFile({
						url: API.chat.audio, // 使用音频识别接口
						filePath: audioPath,
						name: 'audio'
					});
					
					console.log(uploadRes);
					if (uploadRes.statusCode === 200) {
						const resultData = JSON.parse(uploadRes.data);
						if (resultData.success) {
							// 音频识别成功
							const recognizedText = resultData.text;
							
							if (isFromTools) {
								// 如果是来自tools的音频，显示识别结果
								this.chatList.push({
									type: 'ai',
									content: '音频识别结果：' + recognizedText,
									richContent: '音频识别结果：' + recognizedText
								});
								
								// 滚动到最新消息
								this.$nextTick(() => {
									uni.pageScrollTo({
										scrollTop: 99999,
										duration: 300
									});
								});
								
								// 延迟一下，让用户看到识别结果
								await new Promise(resolve => setTimeout(resolve, 500));
								
								// 如果是来自tools的音频，不发送给智能体
								this.isLoading = false;
							} else {
								// 只有当音频不是来自tools时，才将识别结果发送给智能体
								// 重置isLoading状态，以便sendQuestion方法正常执行
								this.isLoading = false;
								
								// 将识别结果作为用户问题发送给智能体
								this.inputValue = recognizedText;
								await this.sendQuestion(true); // 传入true跳过loading检查
							}
						} else {
							// 音频识别失败
							const errorMsg = '音频识别失败：' + resultData.message;
							this.chatList.push({
								type: 'ai',
								content: errorMsg,
								richContent: errorMsg
							});
							
							// 滚动到最新消息
							this.$nextTick(() => {
								uni.pageScrollTo({
									scrollTop: 99999,
									duration: 300
								});
							});
							
							// 重置isLoading状态
							this.isLoading = false;
						}
					} else {
						throw new Error(`Upload Error ${uploadRes.statusCode}`);
					}
				} catch (error) {
					console.error('音频处理失败:', error);
					const errorMsg = `音频处理失败，请稍后再试（错误：${error.message}）`;
					this.chatList.push({
						type: 'ai',
						content: errorMsg,
						richContent: errorMsg
					});
					
					// 滚动到最新消息
					this.$nextTick(() => {
						uni.pageScrollTo({
							scrollTop: 99999,
							duration: 300
						});
					});
				} finally {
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
			// 播放/暂停音频
		playAudio(audioPath) {
			// 找到当前音频消息
			const currentMsg = this.chatList.find(msg => msg.audioPath === audioPath);
			if (!currentMsg) return;
			
			// 如果当前有音频在播放，且是同一个音频，则暂停
			if (this.currentAudioInstance && this.currentAudioInstance.src === audioPath) {
				if (currentMsg.isPlaying) {
					// 暂停音频
					this.currentAudioInstance.stop();
					this.currentAudioInstance = null;
					currentMsg.isPlaying = false;
				}
				return;
			}
			
			// 停止当前正在播放的音频
			if (this.currentAudioInstance) {
				this.currentAudioInstance.stop();
				// 重置其他音频的播放状态
				this.chatList.forEach(msg => {
					if (msg.audioPath !== audioPath) {
						msg.isPlaying = false;
					}
				});
				this.currentAudioInstance = null;
			}
			
			// 创建音频实例
			const audioContext = uni.createInnerAudioContext();
			audioContext.src = audioPath;
			
			// 播放音频
			audioContext.play();
			this.currentAudioInstance = audioContext;
			
			// 标记当前音频为播放状态
			this.chatList.forEach(msg => {
				if (msg.audioPath === audioPath) {
					msg.isPlaying = true;
				} else {
					msg.isPlaying = false;
				}
			});
			
			// 监听音频播放结束
			audioContext.onEnded(() => {
				this.currentAudioInstance = null;
				this.chatList.forEach(msg => {
					if (msg.audioPath === audioPath) {
						msg.isPlaying = false;
					}
				});
			});
			
			// 监听音频错误
			audioContext.onError((err) => {
				console.error('音频播放失败:', err);
				this.currentAudioInstance = null;
				this.chatList.forEach(msg => {
					if (msg.audioPath === audioPath) {
						msg.isPlaying = false;
					}
				});
				uni.showToast({ title: '音频播放失败', icon: 'none' });
			});
		},
		// 处理输入事件
	handleInput() {
		// textarea 使用 auto-height 自动调整高度
	},
	// 监听行数变化，更新容器高度
	handleLineChange(e) {
		const lineCount = e.detail.lineCount;
		const lineHeight = 20;
		const newHeight = lineCount * lineHeight;
		this.inputBoxHeight = (newHeight + 16) + 'px';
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
  padding: 8px;

  background: #fff;
  display: flex;
  align-items: flex-end;
  // gap: 15rpx;
  border-top: 1px solid #f0f8ff;
  border-radius: 12px;

  z-index: 999;
  box-sizing: border-box;

  // width: 360px;
  box-shadow: 0px 0px 20px -10px #000;
}
	
	.mic-btn {
			display: flex;
			align-items: center;
			justify-content: center;
			margin: 0 7px;
			cursor: pointer;
		}
		
		.mic-btn image {
			width: 20px;
			height: auto;
		}
		
		.stop-recording {
			width: 20px;
			height: 20px;
			background-color: #ff4d4f;
			color: white;
			border-radius: 50%;
			display: flex;
			align-items: center;
			justify-content: center;
			font-size: 16px;
			font-weight: bold;
		}
		
		.mic-btn.recording {
			animation: pulse 1s infinite;
		}
		
		@keyframes pulse {
			0% {
				transform: scale(1);
			}
			50% {
				transform: scale(1.1);
			}
			100% {
				transform: scale(1);
			}
		}
	
	.input-box textarea {
  flex: 1;
  padding: 0 12px;
  // background: #ffffff;
  border-radius: 16rpx;
  font-size: 14px;
  color: #333;
  border: none;
  outline: none;
  font-family: inherit;
  line-height: 20px;
  overflow: hidden;
  resize: none;
  background: transparent;
  word-break: break-all;
  white-space: pre-wrap;
  box-sizing: border-box;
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
		margin-left: 10rpx;
		margin-bottom: -5px;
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
		
		/* 音频消息样式 */
		.audio-message {
					background-color: #E6F7FF;
					border: 1px solid #6FD0E0;
					border-radius: 12px;
					padding: 10px;
					max-width: 80%;
					display: flex;
					align-items: center;
					margin-right: 10px;
				}
				
				.audio-wave {
					display: flex;
					align-items: center;
					margin-right: 10px;
				}
				
				.wave-bar {
					width: 4px;
					margin: 0 2px;
					background-color: #6FD0E0;
					border-radius: 2px;
					height: 12px;
				}
				
				/* 播放时的动态音波 */
				.audio-wave .wave-bar {
					animation: wave 1s infinite ease-in-out;
				}
				
				/* 非播放时的音频信息布局 */
				.audio-info-no-wave {
					margin-left: 0;
				}
		
		@keyframes wave {
			0%, 100% { height: 8px; }
			50% { height: 20px; }
		}
		
		.audio-info {
					flex: 1;
					display: flex;
					align-items: center;
					justify-content: space-between;
				}
				
				.audio-label {
					font-size: 14px;
					color: #24292e;
					margin: 0;
				}
				
				.audio-duration {
					font-size: 12px;
					color: #6a737d;
					margin: 0;
				}
		
		.play-btn {
			background-color: #6FD0E0;
			color: white;
			border-radius: 12px;
			padding: 4px 12px;
			font-size: 12px;
			cursor: pointer;
			margin-left: 10px;
		}
		
		.play-btn:hover {
			background-color: #5FB8C8;
		}
</style>
