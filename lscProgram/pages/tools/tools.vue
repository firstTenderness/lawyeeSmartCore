<template>
	<title-bar title="法意智核"></title-bar>
	<view class="global-bg">
		<view 
			class="card" 
			v-for="(item,index) in item" 
			:key="index" 
			:id="'card_' + index"
			:style="{ backgroundImage: 'url(' + item.img + ')' }"
		>
			<view class="title" :style="{color:cardStyleColor[index].title}">
				{{item.title}}
			</view>
			<view class="content" :style="{color:cardStyleColor[index].content}">
				{{item.content}}
			</view>
			<button class="btn" :style="{color:cardStyleColor[index].btn}" @click="showContent(index)">
				{{item.btn}}
			</button>
		</view>
		
		<view class="components" :style="{'--o':comStyle.opacity,'--z':comStyle.zIndex}">
			<view class="contract" id="con" :style="{'--d':conStyle.display}">
				<view class="options">
					<view class="content" v-for="(data,index) in contract" @click="conPlay(index)">
						<image :src="data.src" mode="widthFix"></image>
						<view class="title">
							{{data.str}}
						</view>
					</view>
				</view>
				<view class="exit"  @click="hideModalCon">
					取消
				</view>
			</view>
			
			<view class="dialect" id="dia" :style="{'--d':diaStyle.display}">
				<view class="dialect-box">
					<view class="content mic-btn" @click="toggleRecording" :class="{ 'recording': isRecording }">
						<image v-if="!isRecording" src="https://lsc-program.oss-cn-beijing.aliyuncs.com/static/tools/2-1.png" mode="widthFix"></image>
						<view v-else class="stop-recording">X</view>
						<view class="title">
							{{!isRecording ? '语音输入' : '停止录音'}}
						</view>
					</view>
					<view class="exit"  @click="hideModaldia">
						取消
					</view>
				</view>
			</view>
		</view>
	</view>
	
	
	
</template>

<script>
	
	export default {
		data() {
			return {
				item:[
					{
						img:"https://lsc-program.oss-cn-beijing.aliyuncs.com/static/tools/ContractScan.png",
						title:"合同扫描仪",
						content:"AI自动解析劳务合同，即时提示风险条款",
						btn:"开始扫描"
					},
					{
						img:"https://lsc-program.oss-cn-beijing.aliyuncs.com/static/tools/DialectAssist.png",
						title:"方言助手",
						content:"支持语音与方言输入，提供实时法律咨询与维权指引。",
						btn:"开始识别"
					},
					{
						img:"https://lsc-program.oss-cn-beijing.aliyuncs.com/static/tools/EvidenceBox.png",
						title:"证据收纳盒",
						content:"自动归类整理证据材料，生成合规证据清单。",
						btn:"开始收纳"
					},
					{
						img:"https://lsc-program.oss-cn-beijing.aliyuncs.com/static/tools/BRICSLaw.png",
						title:"金砖法律库",
						content:"整合金砖国家劳务政策，提供跨境维权导航。",
						btn:"开始查找"
					}
				],
				cardStyleColor:[
					{
						title:"#B84A0E",
						content:"#CD5F0D",
						btn:"#E4804B"
					},
					{
						title:"#0E58B8",
						content:"#0066C5",
						btn:"#4B6EE4"
					},
					{
						title:"#1AA37C",
						content:"#0DCD80",
						btn:"#3BC192"
					},
					{
						title:"#871DBC",
						content:"#7D0DCD",
						btn:"#C239D7"
					}
				],
				contract:[
					{
						src:"https://lsc-program.oss-cn-beijing.aliyuncs.com/static/tools/1-1.png",
						str:"拍照"
					},
					{
						src:"https://lsc-program.oss-cn-beijing.aliyuncs.com/static/tools/1-2.png",
						str:"本地图片"
					},
					{
						src:"https://lsc-program.oss-cn-beijing.aliyuncs.com/static/tools/1-3.png",
						str:"微信图片"
					},
				],
				comStyle:{
					opacity:1,
					zIndex:-99
				},
				conStyle:{
					display:"none"
				},
				diaStyle:{
					display:"none"
				},
				// 录音相关
				isRecording: false, // 是否正在录音
				recorderManager: null, // 录音管理器
				audioPath: '', // 录音文件路径
				isLoading: false // 是否正在加载
			};
		},
		methods: {
			// 显示弹窗
			showContent(index){
				if(index<=1){
					this.comStyle.opacity=1
					this.comStyle.zIndex=0
				}
					
				if(index==0){
					this.conStyle.display="block"
				}else if(index==1){
					this.diaStyle.display="block"
				}else if(index==2){
					uni.navigateTo({
						url: '/pages/evidence/evidence'
					})
				}else if(index==3){
					uni.navigateTo({
						url: '/pages/bricsLaw/bricsLaw'
					})
				}
				
			},
			// 关闭弹窗（点击取消触发）
			hideModalCon(){
				this.comStyle.opacity=0
				this.comStyle.zIndex=-50
							
				this.conStyle.display="none"
			},
			hideModaldia(){
				this.comStyle.opacity=0
				this.comStyle.zIndex=-50
							
				this.diaStyle.display="none"
			},
			conPlay(index){
				
				if(index==0){
					// 点击拍照按钮时触发
				    uni.chooseImage({
				      count: 1, // 只拍1张
				      sizeType: ['original'], // 原图
				      sourceType: ['camera'], // 直接调用相机
				      success: (res) => {
				        // res.tempFilePaths[0] 就是拍照得到的临时图片路径
				        const tempFilePath = res.tempFilePaths[0];
				        console.log('拍照成功，图片路径：', tempFilePath);
				        // 存储图片路径到全局存储
				        uni.setStorageSync('tempImagePath', tempFilePath);
				        // 跳转到home页面
				        uni.switchTab({
				          url: '/pages/home/home'
				        });
				      }
				    });
				}else if (index==1){
					uni.chooseImage({
					    count:1,
					    sourceType:['album'],
					    success:res=>{
					      const imgPath = res.tempFilePaths[0]
					      
					      // 存储图片路径到全局存储
					      uni.setStorageSync('tempImagePath', imgPath);
					      // 跳转到home页面
					      uni.switchTab({
							url: '/pages/home/home'
						});
					}
					})
				}else if(index==2){
					// 选择微信聊天记录中的图片
					wx.chooseMessageFile({
						count: 1,
						type: 'image',
						success: (res) => {
							const tempFilePath = res.tempFiles[0].path;
							console.log('微信图片路径：', tempFilePath);
							// 存储图片路径到全局存储
							uni.setStorageSync('tempImagePath', tempFilePath);
							// 跳转到home页面
							uni.switchTab({
								url: '/pages/home/home'
							});
						}
					});
				}
				this.hideModalCon()
			},
			// 切换录音状态
			toggleRecording() {
				// 检查登录状态
				const loginStatus = uni.getStorageSync('userInfo');
				if (!loginStatus.islogin) {
					uni.showToast({ 
					    title: '请先登录后再使用录音功能', 
					    icon: 'none' 
					});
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
				// 关闭方言助手弹窗
				this.hideModaldia();
				
				
				
				// 延迟一下，确保页面跳转完成
				
					// 存储音频路径到全局存储
				uni.setStorageSync('tempAudioPath', audioPath);
				uni.setStorageSync('tempAudioDuration', duration);
				
				// 通知home页面处理音频
				uni.$emit('handleAudio', { audioPath, duration });
				// 跳转到home页面
				uni.switchTab({
					url: '/pages/home/home'
				});
			}
		},
		// 生命周期钩子
		onLoad() {
			// 初始化录音管理器
			this.recorderManager = uni.getRecorderManager();
			
			// 监听录音开始事件
			this.recorderManager.onStart(() => {
				console.log('开始录音');
			});
			
			// 监听录音错误事件
			this.recorderManager.onError((res) => {
				console.error('录音错误:', res);
				this.isRecording = false;
				uni.showToast({ title: '录音失败', icon: 'none' });
			});
		}
	}
	
	
</script>

<style lang="scss">
	page{
		position: relative;
		overflow: hidden;
		height: 100vh;
	}
	.global-bg{
		
		background: none;
		background-color: #EEF7F8;
		
		display: flex;
		justify-content: center;
		flex-wrap: wrap;
		
		border-radius: 11px;
		
		padding-top: 11px;
		padding-bottom: 71px;
		
		/* 确保内容不会超出视口高度 */
		max-height: 100vh;
		overflow: hidden;
	}	
	
	.card{
		width: 347px;
		height:123px;
		background-size: cover;
		background-position: 100% -60px;
		
		
		padding: 17px 0 0 0;
		box-sizing: border-box;
		
		border-radius: 12px;
		
		position: relative;
	}
	
	.card .title{
		font-size: 20px;
		margin-left: 56px;
		margin-bottom: 10px;
		
		font-weight: 800;
		
		color: #000;
	}
	
	.card .content{
		font-size: 12px;
		margin-left: 9px;
		
		width: 160px;
	}
	
	.card .btn{
		height: 28px;
		width: 200px;
		
		position: absolute;
		bottom: 4px;
		left: 50%;
		transform: translateX(-50%);
		
		font-size: 15px;
		font-weight: 700;
		line-height: 28px;
		
		border-radius: 12px;
		
		box-shadow: 0px 0px 5px -3px #000;
	}
	
	@media screen and (max-height: 580px) {
		.card{
			width: 284px;
			height:100px;
			background-size: cover;
			background-position: 100% -60px;
			padding: 10px 0 0 0;
			box-sizing: border-box;
			border-radius: 12px;
			position: relative;
		}
		
		.card .title{
			font-size: 20px;
			margin-left: 56px;
			margin-bottom: 5px;
			font-weight: 800;
			color: #000;
		}
		
		.card .content{
			font-size: 12px;
			margin-left: 9px;
			width: 160px;
		}
		
		.card .btn{
			height: 20px;
			width: 186px;
			position: absolute;
			bottom: 4px;
			left: 50%;
			transform: translateX(-50%);
			font-size: 15px;
			font-weight: 700;
			line-height: 20px;
			border-radius: 12px;
			box-shadow: 0px 0px 5px -3px #000;
		}
	}
	
	
	.components{
		position: absolute;
		left: 0;
		top: 60px;
		width: 100vw;
		height: 90vh;
		
		background-color: #00000033;
		z-index: 50;
		
		opacity: var(--o);
		// display: none;
		translate: 1s all;
		z-index: var(--z);
		.contract{
			display: var(--d);
			width: 100%;
			height: 205px;
			background-color: #fff;
			
			padding-top: 30px;
			
			position: fixed;
			bottom: 0;
			
			border-radius: 20px 20px 0 0;
			box-sizing: border-box;
			.options{
				display: flex;
				justify-content: space-evenly;
				
				.content{
					width: 73px;
					display: flex;
					flex-wrap: wrap;
					justify-content: center;
					image{
						width: 73px;
						height: auto;
					}
					.title{
						font-size: 16px;
					}
				}
				.content:nth-child(2){
					transform: translateY(-6px);
					.title{
						margin-top: 10px;
					}
				}
			}
			.exit{
				width: 100%;
				font-size: 20px;
				font-weight: 300;
				text-align: center;
				position: absolute;
				bottom: 20px;
			}
		}
		.dialect{
			display: var(--d);
			width: 100%;
			height: 245px;
			background-color: #fff;
			// padding-top: 30px;
			
			position: fixed;
			bottom: 0;
			
			border-radius: 20px 20px 0 0;
			box-sizing: border-box;
			// display: flex;
			// justify-content: center;
			.dialect-box{
				display: flex;
				justify-content: center;
				padding-top: 20px;
				.content{
					width: 120px;
					display: flex;
					justify-content: center;
					align-items: center;
					flex-wrap: wrap;
					height: auto;
					// margin-top: -20px;
					
					image{
						width: 102px;
						height: auto;
					}
					.title{
						// margin-top: -150px;
						font-size: 16px;
					}
				}
				.exit{
					width: 100%;
					font-size: 20px;
					font-weight: 300;
					text-align: center;
					position: absolute;
					bottom: 20px;
				}
			}
			
			// 录音相关样式
			.mic-btn {
				position: relative;
				
				.stop-recording {
					width: 102px;
					height: 102px;
					background-color: #FF4757;
					border-radius: 50%;
					display: flex;
					justify-content: center;
					align-items: center;
					font-size: 40px;
					font-weight: bold;
					color: white;
					animation: pulse 1.5s infinite;
				}
				
				@keyframes pulse {
					0% {
						box-shadow: 0 0 0 0 rgba(255, 71, 87, 0.7);
					}
					70% {
						box-shadow: 0 0 0 10px rgba(255, 71, 87, 0);
					}
					100% {
						box-shadow: 0 0 0 0 rgba(255, 71, 87, 0);
					}
				}
			}
		}
	}
	
	
	
</style>