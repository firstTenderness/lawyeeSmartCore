<template>
	<title-bar title="法意智核"></title-bar>
	<view class="global-bg">
		<view class="title">
			历史对话
		</view>
		<view class="record_box">
			<view v-if="records.length === 0" class="empty">
				暂无历史对话记录
			</view>
			<view v-for="(record, index) in records" :key="index" class="card" @click="handleRecordClick(record)">
				<view class="question">{{record.question}}</view>
				<view class="time">{{formatTime(record.createTime)}}</view>
			</view>
		</view>
	</view>
</template>

<script>
	import API from '../../services/api';
	export default {
		data() {
			return {
				records:[]
			};
		},
		onLoad() {

		},
		onShow() {
			this.getChatHistory();
		},
		methods: {
			// 格式化时间
			formatTime(timeStr) {
				if (!timeStr) return '';
				const date = new Date(timeStr);
				return date.toLocaleString('zh-CN', {
					year: 'numeric',
					month: '2-digit',
					day: '2-digit',
					hour: '2-digit',
					minute: '2-digit'
				});
			},
			
			// 获取聊天历史
		async getChatHistory() {
			const userInfo = uni.getStorageSync('userInfo');
			if (!userInfo || !userInfo.userId) {
				// 未登录时清空历史对话记录
				this.records = [];
				uni.showToast({ title: '请先登录', icon: 'none' });
				return;
			}
			
			uni.showLoading({
				title: '加载中...'
			});
			
			try {
				// 发送请求获取聊天历史
				const res = await uni.request({
					url: API.chat.getHistory,
					method: 'GET',
					data: {
						userId: userInfo.userId.toString()
					}
				});

				if (res.statusCode === 200) {
					const resData = res.data;
					if (resData.code === 0) {
						// 成功获取聊天历史
						this.records = resData.data || [];
						// 保存到本地存储，方便历史记录跳转时使用
						uni.setStorageSync('chatRecords', this.records);
					} else {
						console.log('获取历史记录失败，响应:', resData);
						uni.showToast({ title: '获取历史记录失败', icon: 'none' });
					}
				} else {
					console.error('获取聊天历史失败:', res.statusCode);
					uni.showToast({ title: '网络异常，请重试', icon: 'none' });
				}
			} catch (err) {
				console.error('获取聊天历史失败:', err);
				uni.showToast({ title: '网络异常，请重试', icon: 'none' });
			} finally {
				uni.hideLoading();
			}
		},
			
			// 点击历史记录
				handleRecordClick(record) {
					
					// 可以跳转到对话页并加载该会话
					uni.setStorageSync('tempQuestion', record.question);
					uni.setStorageSync('tempSessionId', record.sessionId);
					
					uni.switchTab({
						url: '/pages/home/home',
					});
				}
		}
	}
</script>

<style lang="scss">
	page{
		background-color: #D7FAFF;
		overflow: hidden;
	}
	.global-bg{
		background: none;
		background-color: #EEF7F8 !important;
		min-height: 100vh;
		max-height: 100vh;
		overflow-y: auto;
		box-sizing: border-box;
	}
	.record_box{
		padding-bottom: 80px;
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
	
	.global-bg .record_box .empty{
			width: 344px;
			height: 100px;
			border-radius: 10px;
			background-color: #fff;
			box-shadow: 0 0 20px -16px #000;
			font-size: 0.9rem;
			color: #999;
			display: flex;
			align-items: center;
			justify-content: center;
			margin-top: 20px;
		}
		
		.global-bg .record_box .card{
			width: 344px;
			min-height: 60px;
			border-radius: 10px;
			background-color: #fff;
			box-shadow: 0 0 20px -16px #000;
			font-size: 0.9rem;
			padding: 10px 12px;
			margin-top: 9px;
			box-sizing: border-box;
			cursor: pointer;
			transition: background-color 0.3s;
		}
		
		.global-bg .record_box .card:hover{
			background-color: #f5f5f5;
		}
		
		.global-bg .record_box .card .question{
			line-height: 1.4;
			margin-bottom: 8px;
			color: #333;
			font-size: 14px;
		}
		
		.global-bg .record_box .card .time{
			font-size: 12px;
			color: #999;
			text-align: right;
		}
</style>