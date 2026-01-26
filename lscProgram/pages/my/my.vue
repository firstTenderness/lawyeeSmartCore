<template>
	
	<title-bar title="法意智核" ></title-bar>
	
	<view class="global-bg">
	
		<view class="user">
			<image :src="user.head" mode="widthFix"></image>
	
			<view class="user_name" v-if="!user.islogin">
				<view class="text">
					请登录您的账号
				</view>
				<view class="content">
					登录后可体验更多服务
				</view>
			</view>
			<view class="user_name" v-else>
				{{user.username}}
			</view>
	
			<view class="login-btn" @click="goLogin">
				{{user.islogin ? '退出登录' : '注册/登录'}}
			</view>
		</view>
		
		<view class="options">
			<view v-for="(data,index) in options" 
			:key="index" 
			:id="'option—_' + index"
			class="card">
				<image :src="data.src" mode="widthFix"></image>
				<view class="title">
					{{data.title}}
				</view>
			</view>
		</view>
	</view>
</template>

<script>
	export default {
		data() {
			return {
				user:{
					head:"/static/my/head.png",
					username:"",
					islogin: false
				},
				options:[
					{
						src:"/static/my/Alert octagon.png",
						title:"意见反馈"
					},
					{
						src:"/static/my/Book open.png",
						title:"用户指南"
					},
					{
						src:"/static/my/Help circle.png",
						title:"客服中心"
					},
					{
						src:"/static/my/Map.png",
						title:"关于我们"
					},
					{
						src:"/static/my/User.png",
						title:"账户设置"
					},
					{
						src:"/static/my/Upload.png",
						title:"退出"
					},
				]
				
			};
		},
		methods: {
			goLogin() {
				if (this.user.islogin) {
				  // 退出登录
				  this.user.islogin = false;
				  this.user.name = '';
				  this.user.head = '';
				  uni.setStorageSync('userInfo', ''); // 清除缓存
				} else {
				  // 跳转到登录页
				  uni.navigateTo({ url: '/pages/login/login' });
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
	}
	
	.user .user_name{
		width: 150px;
		// height: 30px;
		margin-left: 5px;
		// margin-right: 3rem;
		
	}
	.user .user_name .text{
		font-size: 15px;
		font-weight: 700;
		
	}
	.user .user_name .content{
		font-size: 10px;
	}
	
	.user .login-btn{
		width: 78px;
		height: 30px;
		border-radius: 16px;
		
		font-size: 13px;
		
		line-height: 30px;
		text-align: center;
		
		color: #fff;
		
		background-color: #6FD0E0;
		
		position: absolute;
		right: 15px;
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
	
	
	
	
	
	
</style>