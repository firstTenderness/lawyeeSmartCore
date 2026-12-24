<template>
		<title-bar title="证据收纳盒" img="" BackPage="/pages/tools/tools" isTabBar="true"></title-bar>
		<view class="global-bg">
			
			<view class="card">
				<view class="card-header">
					<image class="avatar" src="https://lsc-program.oss-cn-beijing.aliyuncs.com/static/home/robot.png" mode="widthFix"></image>
				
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
				<!-- 图片类型显示图片 -->
				<image v-if="evidence.evidenceType === 'photo' || evidence.evidenceType === 'image'" :src="evidence.evidenceUrl" mode="aspectFit" class="evidence_image" @click="previewImage(evidence.evidenceUrl)"/>
				<!-- 音频类型显示音频播放器 -->
				<view v-else-if="evidence.evidenceType === 'audio'" class="evidence_audio">
					<view class="audio_info">
						<view class="audio_icon">🎵</view>
						<view class="audio_name">{{generateEvidenceDescription(evidence)}}</view>
					</view>
					<view class="audio_controls">
						<view class="audio_skip" @click="skipAudio(evidence.evidenceUrl, -5)">-5s</view>
						<view class="audio_play" @click="playAudio(evidence.evidenceUrl)">
							{{playingAudio === evidence.evidenceUrl ? '暂停' : '播放'}}
						</view>
						<view class="audio_skip" @click="skipAudio(evidence.evidenceUrl, 5)">+5s</view>
					</view>
					<!-- 音频进度条 -->
					<view v-if="playingAudio === evidence.evidenceUrl" class="audio_progress">
						<view class="progress_bar" @click="seekAudio(evidence.evidenceUrl, $event)">
							<view class="progress_played" :style="{ width: (audioCurrentTime / audioDuration * 100) + '%' }"></view>
						</view>
						<view class="progress_time">
						{{formatAudioTime(audioCurrentTime)}} / {{formatAudioTime(audioDuration)}}
					</view>
					</view>
				</view>
				<!-- 其他类型显示默认图标 -->
				<view v-else class="evidence_default">
					<view class="default_icon">📄</view>
					<view class="default_name">{{generateEvidenceDescription(evidence)}}</view>
				</view>
				<view class="evidence_info">
					<view v-if="evidence.evidenceType !== 'audio'" class="evidence_name">{{generateEvidenceDescription(evidence)}}</view>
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
	import API from '../../services/api';
export default {
	data() {
		return {
			evidenceList: [],
			isLoading: false,
			options: [
				{
					src: "https://lsc-program.oss-cn-beijing.aliyuncs.com/static/evidence/1-1.png",
					str: "拍照"
				},
				{
					src: "https://lsc-program.oss-cn-beijing.aliyuncs.com/static/evidence/1-2.png",
					str: "音频"
				},
				{
					src: "https://lsc-program.oss-cn-beijing.aliyuncs.com/static/evidence/1-3.png",
					str: "文档"
				},
				{
					src: "https://lsc-program.oss-cn-beijing.aliyuncs.com/static/evidence/1-4.png",
					str: "本地图片"
				},
			],
			playingAudio: '', // 当前正在播放的音频URL
			currentAudioInstance: null, // 当前音频实例
			audioDuration: 0, // 音频总时长
			audioCurrentTime: 0 // 音频当前播放时间
		};
	},
	methods: {
		optionPlay(index) {
			// 获取用户信息
			const userInfo = uni.getStorageSync('userInfo');
			if (!userInfo || !userInfo.userId) {
				uni.showToast({ title: '请先登录', icon: 'none' });
				return;
			}
			const userId = userInfo.userId;

			if (index == 0) {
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
			} else if (index == 1) {
				// 音频
				uni.chooseMedia({
					mediaType: ['audio'],
					success: (res) => {
						const tempFilePath = res.tempFiles[0].tempFilePath;
						// 上传证据
						this.uploadEvidence(tempFilePath, userId, 'audio');
					}
				});
			} else if (index == 2) {
				// 文档
				uni.showToast({ title: '功能开发中', icon: 'none' });
			} else {
				// 本地图片
				uni.chooseImage({
					count: 1,
					sourceType: ['album'],
					success: res => {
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
			async uploadEvidence(filePath, userId, evidenceType) {
				uni.showLoading({ title: '上传中...' });

				try {
					// 从文件路径中提取后缀名
					const lastDotIndex = filePath.lastIndexOf('.');
					const fileExtension = lastDotIndex > -1 ? filePath.substring(lastDotIndex) : '';
					
					// 首先上传图片给智能体，获取图片名称
					const uploadResult = await uni.uploadFile({
						url: API.chat.uploadImage,
						filePath: filePath,
						name: 'images',
						formData: {
							text: '请为这张证据图片取一个合适的名称，名称简洁明了，能够反映图片内容，最多20个字，只需输出名称给我，不用包含任何多余内容',
							stream: "false"
						}
					});
					
					// 提取AI生成的图片名称
					let originalName = '';
					if (uploadResult.statusCode === 200) {
						const resultData = JSON.parse(uploadResult.data);
						if (resultData.response) {
							// 从AI响应中提取图片名称
							originalName = resultData.response.trim();
							// 限制长度为20个字
							if (originalName.length > 20) {
								originalName = originalName.substring(0, 20);
							}
							// 添加文件后缀名
							if (fileExtension && !originalName.includes('.')) {
								originalName += fileExtension;
							}
						} else {
							// 如果AI没有生成名称，使用默认名称
							originalName = '证据_' + Date.now() + fileExtension;
						}
					} else {
						// 如果上传失败，使用默认名称
						originalName = '证据_' + Date.now() + fileExtension;
					}

				// 然后上传证据到后端，使用AI生成的名称
				const evidenceUploadResult = await uni.uploadFile({
					url: API.evidence.upload,
					filePath: filePath,
					name: 'file',
					formData: {
						userId: userId,
						evidenceType: evidenceType,
						originalName: originalName
					}
				});

				if (evidenceUploadResult.statusCode === 200) {
					const resultData = JSON.parse(evidenceUploadResult.data);
					if (resultData.code === 0 && resultData.data) {
						uni.showToast({ title: '证据上传成功', icon: 'success' });
						// 上传成功后刷新证据列表
						this.getEvidenceList();
					} else {
						uni.showToast({ title: '上传失败，请重试', icon: 'none' });
					}
				} else {
					uni.showToast({ title: '上传失败，请重试', icon: 'none' });
				}
			} catch (e) {
				uni.showToast({ title: '上传失败，请重试', icon: 'none' });
			} finally {
				uni.hideLoading();
				}
			},
			// 格式化时间（秒）为 mm:ss 格式
			formatAudioTime(seconds) {
				if (typeof seconds !== 'number' || isNaN(seconds)) {
					return '00:00';
				}
				const mins = Math.floor(seconds / 60);
				const secs = Math.floor(seconds % 60);
				return `${mins.toString().padStart(2, '0')}:${secs.toString().padStart(2, '0')}`;
			},
			// 播放音频
			playAudio(audioUrl) {
				if (this.currentAudioInstance && this.currentAudioInstance.src === audioUrl) {
					// 如果是当前正在播放的音频，暂停它
					this.currentAudioInstance.stop();
					this.currentAudioInstance = null;
					this.playingAudio = '';
					this.audioDuration = 0;
					this.audioCurrentTime = 0;
				} else {
					// 停止当前正在播放的音频
					if (this.currentAudioInstance) {
						this.currentAudioInstance.stop();
						this.currentAudioInstance = null;
					}
					
					// 播放新音频
					const audioContext = uni.createInnerAudioContext();
					audioContext.src = audioUrl;
					audioContext.play();
					this.currentAudioInstance = audioContext;
					this.playingAudio = audioUrl;
					this.audioDuration = 0;
					this.audioCurrentTime = 0;
					
					// 监听音频元数据加载完成
					audioContext.onCanplay(() => {
						this.audioDuration = audioContext.duration || 0;
					});
					
					// 监听音频播放进度
					audioContext.onTimeUpdate(() => {
						this.audioCurrentTime = audioContext.currentTime || 0;
					});
					
					// 监听音频播放结束
					audioContext.onEnded(() => {
						this.playingAudio = '';
						this.currentAudioInstance = null;
						this.audioDuration = 0;
						this.audioCurrentTime = 0;
					});
					
					// 监听音频播放错误
					audioContext.onError((err) => {
						console.error('音频播放失败:', err);
						this.playingAudio = '';
						this.currentAudioInstance = null;
						this.audioDuration = 0;
						this.audioCurrentTime = 0;
					});
				}
			},
			// 控制音频进度
			seekAudio(audioUrl, event) {
				if (this.currentAudioInstance && this.currentAudioInstance.src === audioUrl && this.audioDuration > 0) {
					// 小程序兼容的方式获取点击位置
					let percent = 0;
					
					if (event.detail && event.detail.x) {
						// 小程序环境
						// 简化处理：对于短音频，使用更直接的位置判断
						if (this.audioDuration <= 5) {
							// 对于短音频（<=5秒），使用更精确的位置判断
							if (event.detail.x < 20) {
								// 点击进度条最开始的位置
								percent = 0;
							} else if (event.detail.x > event.currentTarget.offsetWidth - 20) {
								// 点击进度条最末尾的位置
								percent = 1;
							} else {
								// 计算中间位置
								const progressBarWidth = event.currentTarget.offsetWidth || 200;
								percent = event.detail.x / progressBarWidth;
							}
						} else {
							// 对于长音频，使用正常计算
							const progressBarWidth = event.currentTarget.offsetWidth || 200;
							percent = Math.min(1, event.detail.x / progressBarWidth);
						}
					} else {
						// Web环境
						const progressBar = event.currentTarget;
						const rect = progressBar.getBoundingClientRect();
						const clickX = event.clientX - rect.left;
						const rectWidth = rect.width;
						percent = Math.max(0, Math.min(1, clickX / rectWidth));
					}
					
					// 确保百分比在有效范围内
					percent = Math.max(0, Math.min(1, percent));
					
					// 计算目标时间
					let targetTime;
					if (percent === 0) {
						// 点击最开始位置，确保从0秒开始
						targetTime = 0;
					} else {
						// 计算正常的目标时间
						targetTime = Number((percent * this.audioDuration).toFixed(2));
					}
					
					// 设置音频播放位置
					this.currentAudioInstance.seek(targetTime);
					// 立即更新audioCurrentTime，提供更即时的反馈
					this.audioCurrentTime = targetTime;
				}
			},
			// 跳过音频
			skipAudio(audioUrl, seconds) {
				if (this.currentAudioInstance && this.currentAudioInstance.src === audioUrl && this.audioDuration > 0) {
					// 计算新的播放位置
					let newTime = this.audioCurrentTime + seconds;
					// 确保新位置在有效范围内
					newTime = Math.max(0, Math.min(newTime, this.audioDuration));
					// 设置音频播放位置
					this.currentAudioInstance.seek(newTime);
					// 立即更新audioCurrentTime，提供更即时的反馈
					this.audioCurrentTime = newTime;
				}
			},
		// 获取证据列表
		async getEvidenceList() {
			const userInfo = uni.getStorageSync('userInfo');
			if (!userInfo || !userInfo.userId) {
				return;
			}
			const userId = userInfo.userId;

			this.isLoading = true;
			try {
				const res = await uni.request({
					url: API.evidence.list,
					method: 'GET',
					data: {
						userId: userId
					}
				});
				if (res.statusCode === 200) {
					const resData = res.data;
					if (resData.code === 0) {
						this.evidenceList = resData.data || [];
					} else {
						console.error('获取证据列表失败：', resData.message || '未知错误');
					}
				} else {
					console.error('请求失败：', res.statusCode);
				}
			} catch (e) {
				console.error('请求失败：', e);
			} finally {
				this.isLoading = false;
			}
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
		async deleteEvidence(evidenceId) {
			uni.showLoading({ title: '删除中...' });
			try {
					const res = await uni.request({
						url: `${API.evidence.delete}?id=${evidenceId}`,
						method: 'DELETE'
					});
				if (res.statusCode === 200) {
					const resData = res.data;
					if (resData.code === 0) {
						console.log('证据删除成功');
						uni.showToast({ title: '删除成功', icon: 'success' });
						// 删除成功后刷新证据列表
						this.getEvidenceList();
					} else {
						console.error('证据删除失败：', resData.message || '未知错误');
						uni.showToast({ title: '删除失败，请重试', icon: 'none' });
					}
				} else {
					console.error('请求失败：', res.statusCode);
					uni.showToast({ title: '删除失败，请重试', icon: 'none' });
				}
			} catch (e) {
				console.error('请求失败：', e);
				uni.showToast({ title: '删除失败，请重试', icon: 'none' });
			} finally {
				uni.hideLoading();
			}
		},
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
			min-height: calc(100vh - 160px); /* 减去底部工具栏的高度 */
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
			
			/* 音频播放器样式 */
			.evidence_audio{
				width: 100%;
				min-height: 120px;
				border-radius: 8px;
				background-color: #f5f5f5;
				display: flex;
				flex-direction: column;
				padding: 15px;
				box-sizing: border-box;
				gap: 10px;
				}
			
			.audio_info{
				display: flex;
				align-items: center;
				justify-content: flex-start;
				gap: 12px;
				}
			
			.audio_controls{
				display: flex;
				align-items: center;
				justify-content: center;
				gap: 10px;
				}
			
			.audio_icon{
				font-size: 20px;
				}
			
			.audio_name{
				flex: 1;
				min-width: 0;
				font-size: 14px;
				color: #333;
				word-break: break-all;
				line-height: 1.4;
				}
			
			.audio_controls{
				display: flex;
				align-items: center;
				gap: 10px;
				}
			
			.audio_skip{
				background-color: #f0f0f0;
				color: #333;
				padding: 6px 12px;
				border-radius: 16px;
				font-size: 12px;
				cursor: pointer;
				white-space: nowrap;
				border: 1px solid #e0e0e0;
				}
			
			.audio_skip:hover{
				background-color: #e8e8e8;
				}
			
			.audio_play{
				background-color: #1890ff;
				color: white;
				padding: 8px 16px;
				border-radius: 20px;
				font-size: 14px;
				cursor: pointer;
				white-space: nowrap;
				}
			
			/* 音频进度条样式 */
			.audio_progress{
				display: flex;
				flex-direction: column;
				gap: 8px;
				width: 100%;
				}
			
			.progress_bar{
				height: 6px;
				background-color: #e8e8e8;
				border-radius: 3px;
				overflow: hidden;
				cursor: pointer;
				width: 100%;
				}
			
			.progress_played{
				height: 100%;
				background-color: #1890ff;
				border-radius: 3px;
				transition: width 0.1s linear;
				}
			
			.progress_time{
				font-size: 12px;
				color: #666;
				text-align: right;
				}
			
			/* 默认文件样式 */
			.evidence_default{
				width: 100%;
				height: 100px;
				border-radius: 8px;
				background-color: #f5f5f5;
				display: flex;
				align-items: center;
				padding: 0 20px;
				box-sizing: border-box;
				}
			
			.default_icon{
				font-size: 32px;
				margin-right: 20px;
				}
			
			.default_name{
				flex: 1;
				font-size: 14px;
				color: #333;
				word-break: break-all;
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