<template>
	<title-bar title="登录" img="" BackPage="/pages/my/my" isTabBar="true"></title-bar>
	<view class="global-bg">
		<view class="logo">
			<image src="/static/logo.png" mode="widthFix"></image>
			<view class="title">
				法意智核
			</view>
		</view>
		
	
		<!-- 登录按钮区域 -->
		<view class="login-content">
			<view class="login-btn-group">
				<view class="login-btn primary-btn" @click="goRegister()">手机号快捷登录</view>
				<view class="login-btn secondary-btn">短信验证码登录</view>
			</view>
				
			<!-- 协议勾选区域 -->
			<view class="agreement">
				<radio></radio>
				<text>我已阅读并同意</text>
				<text class="link">《用户协议》</text>
				<text>与</text>
				<text class="link">《用户隐私协议》</text>
			</view>
		</view>
		
	</view>
</template>

<script>
	export default {
		data() {
			return {
				
			};
		},
		methods: {
					goRegister(){
						// 跳转到你的注册页面，路径改成你自己的注册页路径！！
						uni.navigateTo({
							url: '/pages/register/register'
						})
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
		min-height: 100vh;
		background: none;
		background-color: #EEF7F8 !important;
		display: flex;
		flex-wrap: wrap;
		justify-content: center;
		// align-items: center;
		max-height: 100vh;
		overflow: hidden;
	}
	/* 原有样式保留 */
		.logo{
			width: 10rem;
			height: 1rem;
			display: flex;
			flex-wrap: wrap;
			justify-content: center;
			align-items: center;
			
			margin-top: 16vh;
			margin-bottom: 14vh;
		}
		.logo image{
			width: 5rem;
			height: auto;
			margin-bottom: 10px;
		}
		.logo .title{
			font-size: 36px;
			font-weight: 700;
		}
		
		.login-content{
			width: 100%;
			height: 150px;
			display: flex;
			justify-content: center;
			// align-items: center;
			flex-wrap: wrap;
		}
	
		/* 新增登录按钮样式 */
		.login-btn-group{
			
			width: 80%;
			// margin: 200px auto 0; /* 调整和logo的间距 */
			display: flex;
			flex-direction: column;
			gap: 15px;
			
			// margin-bottom: -700px;
			
		}
		.login-btn{
			height: 50px;
			line-height: 50px;
			text-align: center;
			border-radius: 25px;
			font-size: 16px;
		}
		.primary-btn{
			background: #6FD0E0;
			color: #fff;
		}
		.secondary-btn{
			background: #fff;
			color: #6FD0E0;
			border: 1px solid #6FD0E0;
		}
	
		/* 协议区域样式 */
		.agreement{
			
			width: 80%;
			// margin: 20px auto 0;
			display: flex;
			align-items: center;
			font-size: 0.6rem;
			color: #999;
			
			margin-top: 5px;
			margin-bottom: 40px;
		}
		.agreement radio{
			transform: scale(0.8);
			margin-right: 5px;
		}
		.agreement .link{
			color: #6FD0E0;
		}
</style>