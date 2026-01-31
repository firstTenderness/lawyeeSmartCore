<template>
	
	<title-bar title="法意智核" ></title-bar>
	
	<view class="global-bg">
	
		<view class="user">
			<image :src="user.avatar" mode="widthFix" />
			<view class="user_name" v-if="!user.islogin">
				<view class="text">
					请登录您的账号
				</view>
				<view class="content">
					登录后可体验更多服务
				</view>
			</view>
			<view class="user_name_r" v-else>
				{{user.username}}
			</view>
	
			
		<view class="login-btn" @click="goLogin" v-if="!user.islogin">
					快捷登录
				</view>
		</view>
		
		<view class="options">
			<view v-for="(data,index) in options" 
			:key="index" 
			:id="'option—_' + index"
			class="card">
				<image :src="data.src" mode="widthFix"></image>
				<!-- 修正引号冲突，v-if 条件用单引号包裹字符串 -->
				  <view class="title" @click="backLogin" v-if="data.title === '退出登录' ">
				    {{data.title}}
				  </view>
				  <view class="title" v-else>
				    {{data.title}}
				  </view>
			</view>
		</view>
		
		<view class="pop_root" v-if="isHidden">
			<view class="pop_content">
				<view class="pot_top">授权登录窗口</view>
				<button class="pop_avatar" open-type="chooseAvatar" @chooseavatar="getAvatar">
					<image class="pop_img" :src="logData.avatar" v-if="logData.avatar"></image>
					<view v-else>头像选择</view>
				</button>
				<input class="pop_name" type="nickname" placeholder="输入昵称" @blur="getName">
				
				<view class="pop_bot">
					<view class="btn" @click="potNo">取消</view>
					<view class="btn log_btn" @click="potYes">确定</view>
				</view>
			</view>
		</view>
	</view>
</template>

<script>
	import API from '../../services/api';
	export default {
		data() {
			return {
				user:{
					userId:"",
					avatar:"https://lsc-program.oss-cn-beijing.aliyuncs.com/static/my/head.png",
					username:"",
					islogin: false
				},
				options:[
					{
						src:"https://lsc-program.oss-cn-beijing.aliyuncs.com/static/my/Alert octagon.png",
						title:"意见反馈"
					},
					{
						src:"https://lsc-program.oss-cn-beijing.aliyuncs.com/static/my/Book open.png",
						title:"用户指南"
					},
					{
						src:"https://lsc-program.oss-cn-beijing.aliyuncs.com/static/my/Help circle.png",
						title:"客服中心"
					},
					{
						src:"https://lsc-program.oss-cn-beijing.aliyuncs.com/static/my/Map.png",
						title:"关于我们"
					},
					{
						src:"https://lsc-program.oss-cn-beijing.aliyuncs.com/static/my/User.png",
						title:"账户设置"
					},
					{
						src:"https://lsc-program.oss-cn-beijing.aliyuncs.com/static/my/Upload.png",
						title:"退出登录"
					},
				]
				,
				isHidden:false,
				logData:{
					avatar:"",
					username:""
				}
			};
		},
		methods: {
			async goLogin() {
			
			uni.login({
				success:async res=>{
					if (res.code) {
					  // 将 code 传给你的后端接口					
						try {
							const result = await uni.request({
								url: API.user.login,
								method: 'POST',
								header: {
									'Content-Type': 'application/json'
								},
								data: { code: res.code }
							});
							
							if (result.statusCode === 200) {
								const resData = result.data;
								if(resData.data!=null){ 								
									this.user.islogin = true;
									this.user.userId= resData.data.id
									this.user.username = resData.data.username;
									this.user.avatar = resData.data.userPic;
									uni.setStorageSync('userInfo', this.user);
									uni.showToast({ title: "微信授权成功" , icon: 'success' });
								}else{
									uni.showToast({ title: resData.message , icon: 'error' });
									this.isHidden=true
								}
							} else {
								throw new Error(`HTTP Error ${result.statusCode}`);
							}
						} catch (err) {
							console.error("请求失败：", err);
							uni.showToast({ title: "登录失败，请重试" , icon: 'error' });
						}
					} else {
						console.error('获取凭证失败：' + res.errMsg);
						uni.showToast({ title: "获取凭证失败" , icon: 'error' });
					}
				},
				fail: (err) => {
					console.error('调用 uni.login 失败：', err);
					uni.showToast({ title: "登录失败，请重试" , icon: 'error' });
				}
			});
			
			  
			
		},
			backLogin() {
				if (!this.user.islogin) return;
				
				// 退出登录
				this.user.islogin = false;
				this.user.username = '';
				this.user.avatar = 'https://lsc-program.oss-cn-beijing.aliyuncs.com/static/my/head.png';
				// 清除用户信息缓存
				uni.setStorageSync('userInfo', '');
				// 清除历史对话相关缓存
				uni.removeStorageSync('chatRecords');
				uni.removeStorageSync('currentSessionId');
				uni.removeStorageSync('tempQuestion');
				uni.removeStorageSync('tempSessionId');
				uni.showToast({ title: '已退出登录', icon: 'success' });
			}
			,
			potNo(){
				this.isHidden=false
				this.logData.avatar=""
				this.logData.username=""
				this.logData.password=""
			},
			getAvatar(e){
				// console.log(e.target.avatarUrl);
				this.logData.avatar=e.target.avatarUrl
			},
			getName(e){
				
				
				this.logData.username=e.detail.value.trim();
			}
			,
			async potYes() {
			
			if(!this.logData.avatar){
				uni.showToast({icon:"error",title:"头像未设置", duration: 1500 })
				return
			}else if(!this.logData.username){ 
				uni.showToast({icon:"error",title:"昵称未设置", duration: 1500 })
				return
			}
			// 先上传头像到阿里云OSS
			try {
				const uploadRes = await uni.uploadFile({
					url: API.user.uploadAvatar,
					filePath: this.logData.avatar,
					name: 'file',
					header: {
						'Content-Type': 'multipart/form-data'
					}
				});
				
				if (uploadRes.statusCode === 200) {
					const uploadData = JSON.parse(uploadRes.data);
					if (uploadData.code === 0 && uploadData.data) {
						const ossAvatarUrl = uploadData.data;
						
						
						// 上传成功后，调用注册接口
						const loginRes = await new Promise((resolve, reject) => {
							uni.login({
								success: resolve,
								fail: reject
							});
						});
						
						if (loginRes.code) {
							// 准备注册参数
							const registerData = {
								avatarUrl: ossAvatarUrl,
								username: this.logData.username,
								weCode: loginRes.code
							};
							
							
							// 直接调用注册接口
							const result = await uni.request({
								url: API.user.register,
								method: 'POST',
								header: {
									'Content-Type': 'application/x-www-form-urlencoded'
								},
								data: registerData
							});
							
							if (result.statusCode === 200) {
								const resData = result.data;
								if(resData.code==0){
									this.isHidden=false
									this.user.islogin = true;
									this.user.userId= resData.data.id
									this.user.username = resData.data.username;
									this.user.avatar = resData.data.userPic;
									uni.setStorageSync('userInfo', this.user);
									uni.showToast({ title: "微信授权成功" , icon: 'success' });
								}else{
									uni.showToast({ title: resData.message || "注册出错" , icon: 'error' });
								}
							} else {
								throw new Error(`HTTP Error ${result.statusCode}`);
							}
						} else {
							console.error('获取凭证失败：' + loginRes.errMsg);
							uni.showToast({ title: '获取凭证失败', icon: 'none' });
						}
					} else {
						console.error('头像上传失败：', uploadData.message || '未知错误');
						uni.showToast({ title: '头像上传失败，请重试', icon: 'none' });
					}
				} else {
					throw new Error(`Upload Error ${uploadRes.statusCode}`);
				}
			} catch (e) {
				console.error('操作失败：', e);
				uni.showToast({ title: '操作失败，请重试', icon: 'none' });
			}
		}
		},
		onLoad() {
			// 页面加载时读取缓存的登录状态
			const userInfo = uni.getStorageSync('userInfo');
			if (userInfo) {
			this.user = userInfo;
			}
		}
	}
</script>

<style lang="scss">
	page{
		overflow: hidden;
		height: 100vh;
	}
	.global-bg{
		background: none;
		background-color: #EEF7F8;
		max-height: 100vh;
		overflow: hidden;
	}
	
	.user{
		width: 100%;
		height: 70px;
		
		display: flex;
		align-items: center;
		// justify-content: center;
		
		position: relative;
	}
	.user image{
		margin-left: 1rem;
		width: 48px;
		height: auto;
		border-radius: 50%;
	}
	
	.user .user_name{
		width: 150px;
		// height: 30px;
		margin-left: 5px;
		// margin-right: 3rem;
		
	}
	.user .user_name_r{
		margin-left: 20rpx;
		font-size: 45rpx;
		font-weight: 700;
	}
	
	.user .user_name .text{
		font-size: 15px;
		font-weight: 700;
		
	}
	.user .user_name .content{
		font-size: 10px;
	}
	
	.user .login-btn{
				width: 88px;
				height: 30px;
				border-radius: 16px;
				
				font-size: 13px;
				
				line-height: 30px;
				text-align: center;
				
				color: #fff;
				
				background-color: #6FD0E0;
				
				position: absolute;
				right: 15px;
				
				cursor: pointer;
				user-select: none;
				-webkit-tap-highlight-color: transparent;
				
				/* 增加点击反馈效果 */
				transition: background-color 0.3s;
			}
			
			.user .login-btn:active {
				background-color: #5BC0D0;
			}
	
	.options{
		background-color: #fff;
		border-radius: 12px;
		overflow: hidden;
		
		margin: 0 14px 0 14px;
		
		box-shadow: 0px 5px 20px -15px #000;
	}
	
	.options .card{
		width: 355px;
		height: 50px;
		display: flex;
		align-items: center;
		padding-left: 14px;
		
		font-size: 15px;
		position: relative;
	}
	
	.options .card:not(:last-child)::after{
		content:'';
		position:absolute;
		left:30px;
		right:60px;
		bottom:0;
		height:1px;
		background:#e6e6e6;
	}
	.options image{
		width: 16px;
		height: auto;
		margin-right: 10px;
	}
	
	.pop_root{
		position: fixed;
		top: 0;
		right: 0;
		bottom: 0;
		left: 0;
		background: #0000008c;
		z-index: 1000;
		
	}
	
	.pop_content{
		position: fixed;
		bottom: 0;
		right: 0;
		left: 0;
		// height: 300rpx;
		background:white;
		
		display: flex;
		flex-direction: column;
		align-items: center;
		border-radius: 30rpx 30rpx 0 0;
		padding-bottom: 30rpx;
	}
	
	.pot_top{
		font-size: 48rpx;
		margin-top: 30rpx;
	}
	
	.pop_avatar{
		width: 180rpx;
		height: 180rpx;
		border-radius: 50%;
		background: gray;
		font-size: 30rpx;
		display: flex;
		align-items: center;
		justify-content: center;
		margin: 30rpx;
		padding: 0;
		color: #fff;
	}
	
	.pop_img{
		width: 100%;
		height: 100%;
	}
	
	.pop_name{
		width: 300rpx;
		border: 1px solid gray;
		border-radius: 25rpx;
		padding: 5rpx 20rpx;
		text-align: center;
		margin-bottom: 30rpx;
	}
	
	
	.pop_bot{
		display: flex;
	}
	
	.btn{
		width: 150rpx;
		height: 50rpx;
		line-height: 50rpx;
		border: 1px solid gray;
		border-radius: 20rpx;
		text-align: center;
	}
	
	.log_btn{
		background-color: #6FD0E0;
		color: #fff;
		margin-left: 60rpx;
	}
	
</style>