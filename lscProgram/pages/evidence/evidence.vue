<template>
	<title-bar title="证据收纳盒" img="" BackPage="/pages/tools/tools" isTabBar="true"></title-bar>
	<view class="global-bg">
		
		<view class="card">
			<view class="card-header">
				<image class="avatar" src="/static/home/robot.png" mode="widthFix"></image>
			
				<view class="title">AI法律助手</view>	
			</view>
			<view class="greeting">
					Hi~，我是你的AI公益律师——法意智核，我们
					支持聊天记录、文档、音频等多种证据材料，
					为您生成合规证据清单。
			</view>
		</view>
		
		
		<view class="tools">
			<view class="tool_card">
				<view class="option" v-for="(data,index) in options" :id="'card_' + index">
					<image :src="data.src" mode="widthFix"></image>
					<view class="title">
						{{data.str}}
					</view>
				</view>
			</view>
			<view class="text">
				选择收集方式
			</view>
		</view>
	</view>
</template>

<script>
	export default {
		data() {
			return {
				options:[
					{
						src:"/static/evidence/1-1.png",
						str:"拍照"
					},
					{
						src:"/static/evidence/1-2.png",
						str:"音频"
					},
					{
						src:"/static/evidence/1-3.png",
						str:"文档"
					},
					{
						src:"/static/evidence/1-4.png",
						str:"本地图片"
					},
				]
			};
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
		display: flex;
		justify-content: center;
		flex-wrap: wrap;
		max-height: 100vh;
		overflow: hidden;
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
		padding: 10px 10px 0 10px;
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
	
	
	.tools{
		width: 351px;
		height: 130px;
		background-color: #fff;
		
		position: fixed;
		bottom: 10px;
		// left: 0;
		// right: 0;
		
		border-radius: 12px;
		box-shadow: 0 0 10px -3px #000;
		padding-top: 30px;
		
	}
	
	.tool_card{
		display: flex;
		justify-content: space-evenly;
	}
	.option{
		width: 65px;
		display: flex;
		flex-wrap: wrap;
		justify-content: center;
	}
	.tool_card .option image{
		width: 35px;
		height: auto;
	}
	
	.tool_card .option .title{
		font-size: 16px;
	}
	
	.tools .text{
		width: 100%;
		text-align: center;
		
		position: absolute;
		bottom: 20px;
	}
</style>