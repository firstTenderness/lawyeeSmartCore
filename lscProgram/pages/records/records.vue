<template>
	<title-bar title="法意智核"></title-bar>
	<view class="global-bg">
		<view class="title">
			历史对话
		</view>
		<view class="record_box">
			<view v-for="(str,index) in records" :key="index" class="card">
				{{str}}
			</view>
		</view>
	</view>
</template>

<script>
	export default {
		data() {
			return {
				records:[
					"老板拖欠工资电话不接咋办？",
					"在建筑工地受伤后，老板只付了医药费，后续..",
					"公司说我是'临时工'不给交社保，我该怎么争取"
				]
			};
		},
		onLoad() {
			// 我就先预留了，设置几个假的先
			//this.getCardData();
		},
		methods: {
			
			async getCardData() {
		
				uni.showLoading({
					title: '加载中...'
				})
				
				try {
					// 发送请求
					const res = await uni.request({
						url: '#', // 接口地址
						method: 'GET', // 请求方式：GET/POST 二选一
						data: { // GET传参-请求参数，无参数可以删掉这个属性
							type: 'tools',
							version: 1
						}
						
					})
					
					//接收数据
					const result = res[1].data; 
					console.log('接口返回的数据', result);
					if(result.code === 200){ // 接口成功的状态码，按后端实际的写
						this.records = result.data; // 把后端返回的数据赋值给数组，页面自动渲染
					}else{
						uni.showToast({ title: result.msg, icon: 'none' })
					}
					
				} catch (err) {
					
					console.log('请求失败', err);
					uni.showToast({ title: '网络异常，请重试', icon: 'none' })
				} finally {
					
					uni.hideLoading();
				}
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
		background-color: #EEF7F8 !important;
		max-height: 100vh;
		overflow: hidden;
	}
	
	.global-bg .title{
		width: 100%;
		height: 35px;
		line-height: 35px;
		font-size: 15;
		font-weight: 600;
		
		text-align: center;
		
	}
	
	.global-bg .record_box{
		display: flex;
		flex-wrap: wrap;
		justify-content: center;
		
		gap: 9px;
	}
	
	.global-bg .record_box .card{
		width: 344px;
		height: 36px;
		border-radius: 10px;
		
		
		background-color: #fff;
		box-shadow: 0 0 20px -16px #000;
		
		font-size: 0.9rem;
		padding-left: 9px;
		line-height: 36px;
		
		box-sizing: border-box;
		
	}
</style>