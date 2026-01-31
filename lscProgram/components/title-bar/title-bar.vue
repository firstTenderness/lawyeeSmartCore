<template>
	
	
	<view class="title-bar" >
		<view class="state-bar" :style="{ height: (statusBarHeight-10) + 'px' }">
			
		</view>
		<view class="title-content">
			<image src="https://lsc-program.oss-cn-beijing.aliyuncs.com/static/titleBar/back.png" v-if="BackPage && BackPage.trim()" mode="widthFix" class="back" @click="back(BackPage)"></image>
			<image :src="img" mode="widthFix" v-if="img && img.trim()" class="icon"></image>
			<view class="title">{{title}}</view>
		</view>
		
	</view>
</template>

<script>
	export default {
		name:"title-bar",
		props:{
			title:{
				type: String, // 修正你的typeo拼写错误
				default: ''
			},
			img:{
				type: String,
				default: 'https://lsc-program.oss-cn-beijing.aliyuncs.com/static/logo.png'
			},
			BackPage:{
				type: String,
				default: ""
			},
			isTabBar: {
				type: Boolean,
				default: false // 默认非 tab 页面
			}
		},
		created(){
			const systemInfo = uni.getSystemInfoSync();
			this.statusBarHeight = systemInfo.statusBarHeight;
			// console.log('真实高度', this.statusBarHeight) // 打印24/44，不是0
		},
		methods:{
			back(BackPage){
				if (this.isTabBar)   uni.switchTab({ url: BackPage });
				else uni.navigateTo({ url: BackPage });
			}
		}
		
	}
</script>

<style lang="scss" scoped>
	
	.state-bar,.title-content{
		background-color: #D3F8FD; // 你的浅蓝色背景
	}
	
	.title-bar{
		z-index: 9999; // 置顶不被其他内容覆盖
				
		position: sticky;
		top: 0; 
	}
	
	.title-content {
		width: 100%;
		height: 60px;

		display: flex;
		justify-content: center;
		align-items: center;
		gap: 12rpx; // logo和文字间距，美观
	}
	
	.title-bar .back{
		width: 34px;
		position: absolute;
		left: 10px;
	}

	/* logo图片缩小+防变形 终极写法 */
	.title-bar .icon {
		width: 20px !important; 
		height: auto;
		display: block; // 消除小程序image默认留白
	}
	
	.title {
		font-size: 18px;
		color: #000;
		font-weight: 800;
	}
</style>