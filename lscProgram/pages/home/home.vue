<template>

	<title-bar title="法意智核"></title-bar>
	<view class="global-bg">
		<view class="ai-lawyer-page">
			<view class="card">
				<view class="card-header">
					<image class="avatar" src="/static/home/robot.png" mode="widthFix"></image>
					<view class="title">AI法律助手</view>		
				</view>
				<view class="greeting">
					Hi~，我是你的AI公益律师——法意智核，<br>
					帮你守住每一份应得的权益。
				</view>
				<view class="hint">猜你想问</view>
			</view>
			
			<view class="issue-tab">
				<view class="issue" v-for="(item,index) in item" :key="index" :id="index">
					
						<view class="text">
							{{item}}
						</view>
						<image src="/static/home/Chevrons right.png" mode="widthFix"></image>
					
				</view>
			</view>		
		</view>
	</view>
	<view class="input-box">
		<image src="/static/home/Mic.png" mode="widthFix"></image>
		<input 
		  type="text" 
		  placeholder="请输入你的法律问题..." 
		  placeholder-class="input-placeholder"
		  v-model="inputValue"
		/>
		<view class="submit-btn">发送</view>
		
	</view>
</template>

<script>
	export default {
		data() {
			return {
				item:[
					"只有微信聊天记录能当证据吗",
					"合同里写自愿放弃社保，能签吗",
					"老板方言说扣我工钱，我能维权吗"
				]
			};
		}
	}
</script>

<style lang="scss" scoped>

	.global-bg{
		background: linear-gradient(0deg, #D7FAFF 20%, #FFFFFF 50%,#D7FAFF 80%);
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
	  width: 46px;
	  height: 29px;
	  line-height: 29px;
	  text-align: center;
	  background: #6FD0E0;
	  color: #fff;
	  font-size: 14px;
	  font-weight: 600;
	  border-radius: 40px;
	}
</style>
