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
						support聊天记录、文档、音频等多种证据材料，
						为您生成合规证据清单。
				</view>
			</view>
			
			<!-- 证据列表 -->
			<view class="evidence_list" v-if="evidenceList.length > 0">
				<view class="list_title">我的证据</view>
				<view class="evidence_item" v-for="(evidence, index) in evidenceList" :key="index">
					<image :src="evidence.evidenceUrl" mode="aspectFit" class="evidence_image" @click="previewImage(evidence.evidenceUrl)"></image>
					<view class="evidence_info">
						<view class="evidence_name">{{generateEvidenceDescription(evidence)}}</view>
						<view class="evidence_type">{{getEvidenceTypeText(evidence.evidenceType)}}</view>
						<view class="evidence_time">{{formatTime(evidence.createTime)}}</view>
					</view>
					<view class="evidence_actions">
						<view class="delete_btn" @click="showDeleteConfirm(evidence)">删除</view>
					</view>
				</view>
			</view>
			
			<!-- 空状态 -->
			<view class="empty_state" v-else-if="!isLoading && evidenceList.length === 0">
				<view class="empty_text">暂无证据记录</view>
				<view class="empty_hint">点击下方按钮开始收集证据</view>
			</view>
			
			<!-- 加载状态 -->
			<view class="loading_state" v-if="isLoading">
				<view class="loading"></view>
				<view class="loading_text">加载中...</view>
			</view>
			
			
			
			<view class="tools">
				<view class="tool_card">
					<view class="option" v-for="(data,index) in options" :id="'card_' + index" @click="optionPlay(index)">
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
				evidenceList: [],
				isLoading: false,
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
		},
		methods:{
			optionPlay(index){
				// 获取用户信息
				const userInfo = uni.getStorageSync('userInfo');
				if (!userInfo || !userInfo.userId) {
					uni.showToast({ title: '请先登录', icon: 'none' });
					return;
				}
				const userId = userInfo.userId;
				
				if(index==0){
					// 拍照
					uni.chooseImage({
					  count: 1, // 只拍1张
					  sizeType: ['original'], // 原图
					  sourceType: ['camera'], // 直接调用相机
					  success: (res) => {
					    const tempFilePath = res.tempFilePaths[0];
					    
					    // 上传证据
					    this.uploadEvidence(tempFilePath, userId, 'photo');
					  },
					});
				}else if(index==1){
					// 音频
					uni.showToast({ title: '功能开发中', icon: 'none' });
				}else if(index==2){
					// 文档
					uni.showToast({ title: '功能开发中', icon: 'none' });
				}else{
					// 本地图片
					uni.chooseImage({
					    count:1,
					    sourceType:['album'],
					    success:res=>{
					      const imgPath = res.tempFilePaths[0]
					      // 上传证据
					      this.uploadEvidence(imgPath, userId, 'image');
					     }
					})
				}
			},
			// 生成证据的AI简单说明
			generateEvidenceDescription(evidence) {
				// 优先使用智能体生成的名称
				if (evidence.originalName && evidence.originalName !== '') {
					// 限制长度为20个字
					if (evidence.originalName.length > 20) {
						return evidence.originalName.substring(0, 17) + '...';
					}
					return evidence.originalName;
				}
				
				// 如果没有智能体生成的名称，使用默认逻辑
				const typeMap = {
					'photo': '照片证据',
					'image': '图片证据',
					'audio': '音频证据',
					'document': '文档证据'
				};
				
				// 获取文件扩展名
				const fileName = evidence.originalName;
				const ext = fileName.split('.').pop().toLowerCase();
				
				// 根据文件类型生成描述
				let description = typeMap[evidence.evidenceType] || '证据材料';
				
				// 根据扩展名添加更具体的描述
				if (['jpg', 'jpeg', 'png', 'gif'].includes(ext)) {
					description += ' - 图片文件';
				} else if (['pdf', 'doc', 'docx', 'txt'].includes(ext)) {
					description += ' - 文档文件';
				} else if (['mp3', 'wav', 'm4a'].includes(ext)) {
					description += ' - 音频文件';
				}
				
				// 限制长度为20个字
				if (description.length > 20) {
					description = description.substring(0, 17) + '...';
				}
				
				return description;
			},
			// 上传证据到后端
			uploadEvidence(filePath, userId, evidenceType) {
				uni.showLoading({ title: '上传中...' });
				
				// 首先上传图片给智能体，获取图片名称
				uni.uploadFile({
					url: 'http://localhost:8000/chat/image',
					filePath: filePath,
					name: 'images',
					formData: {
						text: '请为这张证据图片取一个合适的名称，名称要简洁明了，能够反映图片内容，最多20个字',
						stream: "false"
					},
					header: {
						'Content-Type': 'multipart/form-data'
					},
					success: (aiRes) => {
						try {
							const aiResponse = JSON.parse(aiRes.data);
							
							// 提取AI生成的图片名称
							let originalName = '';
							if (aiResponse && aiResponse.response) {
								// 从AI响应中提取图片名称
								originalName = aiResponse.response.trim();
								// 限制长度为20个字
								if (originalName.length > 20) {
									originalName = originalName.substring(0, 20);
								}
							} else {
								// 如果AI没有生成名称，使用默认名称
								originalName = '证据_' + Date.now();
							}
							
							// 然后上传证据到后端，使用AI生成的名称
							uni.uploadFile({
								url: 'http://localhost:8080/api/evidence/upload',
								filePath: filePath,
								name: 'file',
								header: {
									'Content-Type': 'multipart/form-data'
								},
								formData: {
									userId: userId,
									evidenceType: evidenceType,
									originalName: originalName
								},
								success: (uploadRes) => {
									try {
										const res = JSON.parse(uploadRes.data);
										if (res.code === 0 && res.data) {
											uni.showToast({ title: '证据上传成功', icon: 'success' });
											// 上传成功后刷新证据列表
											this.getEvidenceList();
										} else {
											uni.showToast({ title: '上传失败，请重试', icon: 'none' });
										}
									} catch (e) {
										uni.showToast({ title: '上传失败，请重试', icon: 'none' });
									}
								},
								fail: (err) => {
									uni.showToast({ title: '上传失败，请重试', icon: 'none' });
								},
								complete: () => {
									uni.hideLoading();
								}
							});
						} catch (e) {
							uni.showToast({ title: '获取图片名称失败，请重试', icon: 'none' });
							uni.hideLoading();
						}
					},
					fail: (err) => {
						uni.showToast({ title: '获取图片名称失败，请重试', icon: 'none' });
						uni.hideLoading();
					}
				});
			},
			// 获取证据列表
			getEvidenceList() {
				const userInfo = uni.getStorageSync('userInfo');
				if (!userInfo || !userInfo.userId) {
					return;
				}
				const userId = userInfo.userId;
				
				this.isLoading = true;
				uni.request({
					url: 'http://localhost:8080/api/evidence/list',
					method: 'GET',
					data: {
						userId: userId
					},
					success: (res) => {
						try {
							if (res.statusCode === 200 && res.data && res.data.code === 0) {
								this.evidenceList = res.data.data || [];
								
							} else {
								console.error('获取证据列表失败：', res.data?.message || '未知错误');
							}
						} catch (e) {
							console.error('解析响应失败：', e);
						}
					},
					fail: (err) => {
						console.error('请求失败：', err);
					},
					complete: () => {
						this.isLoading = false;
					}
				});
			},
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
			// 获取证据类型文本
			getEvidenceTypeText(type) {
				const typeMap = {
					'photo': '拍照',
					'image': '本地图片',
					'audio': '音频',
					'document': '文档'
				};
				return typeMap[type] || type;
			},
			// 预览图片
			previewImage(url) {
				uni.previewImage({
					urls: [url],
					current: 0
				});
			},
			// 显示删除确认对话框
			showDeleteConfirm(evidence) {
				uni.showModal({
					title: '确认删除',
					content: '确定要删除这个证据吗？删除后无法恢复。',
					confirmText: '删除',
					cancelText: '取消',
					confirmColor: '#FF3B30',
					success: (res) => {
						if (res.confirm) {
							this.deleteEvidence(evidence.id);
						}
					}
				});
			},
			// 删除证据
			deleteEvidence(evidenceId) {
				uni.showLoading({ title: '删除中...' });
				uni.request({
					url: 'http://localhost:8080/api/evidence/delete?id=' + evidenceId,
					method: 'DELETE',
					success: (res) => {
						try {
							if (res.statusCode === 200 && res.data && res.data.code === 0) {
								console.log('证据删除成功');
								uni.showToast({ title: '删除成功', icon: 'success' });
								// 删除成功后刷新证据列表
								this.getEvidenceList();
							} else {
								console.error('证据删除失败：', res.data?.message || '未知错误');
								uni.showToast({ title: '删除失败，请重试', icon: 'none' });
							}
						} catch (e) {
							console.error('解析响应失败：', e);
							uni.showToast({ title: '删除失败，请重试', icon: 'none' });
						}
					},
					fail: (err) => {
						console.error('请求失败：', err);
						uni.showToast({ title: '删除失败，请重试', icon: 'none' });
					},
					complete: () => {
						uni.hideLoading();
					}
				});
			}
		},
		// 页面加载时获取证据列表
		onShow() {
			this.getEvidenceList();
		}
	}
</script>

<style lang="scss">
	page{
			min-height: 100vh;
			background-color: #EEF7F8;
		}
	.global-bg{
			background: none;
			display: flex;
			flex-direction: column;
			align-items: center;
			
			background-color: #EEF7F8 !important;
			min-height: 100vh;
			overflow-y: auto;
			box-sizing: border-box;
			padding-bottom: 160px; /* 为底部工具栏留出空间 */
			padding-top: 20px;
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
			width: 100%;
			max-width: 351px;
			height: 130px;
			background-color: #fff;
			
			position: fixed;
			bottom: 10px;
			left: 0;
			right: 0;
			margin: 0 auto;
			
			border-radius: 12px;
			box-shadow: 0 -2px 10px rgba(0, 0, 0, 0.1);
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
		
		/* 证据列表样式 */
		.evidence_list{
			width: 100%;
			max-width: 351px;
			padding: 0 20px;
			margin-top: 20px;
			box-sizing: border-box;
			align-self: center;
		}
		
		.list_title{
			font-size: 18px;
			font-weight: 600;
			margin-bottom: 15px;
			color: #333;
		}
		
		.evidence_item{
				background-color: #fff;
				border-radius: 10px;
				padding: 15px;
				margin-bottom: 15px;
				box-shadow: 0 2px 8px rgba(0, 0, 0, 0.1);
				display: flex;
				flex-direction: column;
				gap: 10px;
				position: relative;
			}
		
		.evidence_image{
				width: 100%;
				height: 200px;
				border-radius: 8px;
				object-fit: contain;
				background-color: #f5f5f5;
				cursor: pointer;
			}
		
		.evidence_info{
			display: flex;
			flex-direction: column;
			gap: 5px;
		}
		
		.evidence_name{
			font-size: 16px;
			font-weight: 500;
			color: #333;
		}
		
		.evidence_type{
			font-size: 14px;
			color: #666;
			background-color: #f0f0f0;
			width: fit-content;
			padding: 2px 8px;
			border-radius: 10px;
		}
		
		.evidence_time{
				font-size: 12px;
				color: #999;
			}
			
			/* 证据操作按钮样式 */
			.evidence_actions{
				position: absolute;
				bottom: 10px;
				right: 10px;
				display: flex;
				gap: 10px;
			}
			
			.delete_btn{
				background-color: #FF3B30;
				color: #fff;
				font-size: 12px;
				padding: 4px 10px;
				border-radius: 12px;
				cursor: pointer;
				opacity: 0.8;
			}
			
			.delete_btn:hover{
				opacity: 1;
			}
		
		/* 空状态样式 */
		.empty_state{
			width: 100%;
			display: flex;
			flex-direction: column;
			align-items: center;
			margin-top: 60px;
			gap: 15px;
		}
		
		.empty_state image{
			width: 120px;
			height: auto;
		}
		
		.empty_text{
			font-size: 16px;
			font-weight: 500;
			color: #666;
		}
		
		.empty_hint{
			font-size: 14px;
			color: #999;
		}
		
		/* 加载状态样式 */
		.loading_state{
			width: 100%;
			display: flex;
			flex-direction: column;
			align-items: center;
			margin-top: 60px;
			gap: 15px;
		}
		
		.loading{
			width: 40px;
			height: 40px;
			border: 3px solid #f3f3f3;
			border-top: 3px solid #1890ff;
			border-radius: 50%;
			animation: spin 1s linear infinite;
		}
		
		@keyframes spin {
			0% { transform: rotate(0deg); }
			100% { transform: rotate(360deg); }
		}
		
		.loading_text{
			font-size: 14px;
			color: #666;
		}
	</style>