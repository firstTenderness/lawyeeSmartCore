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
			<button class="btn" :style="{color:cardStyleColor[index].btn}">
				{{item.btn}}
			</button>
		</view>
	</view>
</template>

<script>
	
	export default {
		data() {
			return {
				item:[
					{
						img:"/static/tools/ContractScan.png",
						title:"合同扫描仪",
						content:"AI自动解析劳务合同，即时提示风险条款",
						btn:"开始扫描"
					},
					{
						img:"/static/tools/DialectAssist.png",
						title:"方言助手",
						content:"支持语音与方言输入，提供实时法律咨询与维权指引。",
						btn:"开始识别"
					},
					{
						img:"/static/tools/EvidenceBox.png",
						title:"证据收纳盒",
						content:"自动归类整理证据材料，生成合规证据清单。",
						btn:"开始收纳"
					},
					{
						img:"/static/tools/BRICSLaw.png",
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
				]
			};
		}
	}
	
	
</script>

<style lang="scss">
	
	.global-bg{
		
		background: none;
		background-color: #EEF7F8;
		
		display: flex;
		justify-content: center;
		flex-wrap: wrap;
		
		border-radius: 11px;
		
		padding-top: 11px;
		padding-bottom: 71px;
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
	}
	
</style>