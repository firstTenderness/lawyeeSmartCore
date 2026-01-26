<template>
  <title-bar title="金砖法律库" img="" BackPage="/pages/tools/tools" isTabBar="true"></title-bar>
  <view class="global-bg">
    <!-- 搜索框 -->
    <view class="search-box">
      <input type="text" placeholder="输入问题，如：巴西最低工资是多少？" v-model="searchText" />
      <image src="/static/bricsLaw/Icon.png" mode="widthFix" />
    </view>

    <!-- 高频问题 -->
    <view class="hot-question">
      <view class="section-title">高频问题</view>
      <view class="question-list">
        <view class="question-item" v-for="(item, index) in hotQuestions" :key="index" @click="goQuestionDetail(item)">
          <text class="question-text">{{item.title}}</text>
        </view>
      </view>
    </view>

    <!-- 功能卡片 -->
    <view class="function-grid">
      <view class="function-card" v-for="(item, index) in functionList" :key="index" @click="goFunction(item.path)">
        <text class="card-text">{{item.title}}</text>
      </view>
    </view>
  </view>
</template>

<script>
export default {
  data() {
    return {
      searchText: '',
      hotQuestions: [
        { title: '俄罗斯建筑最低工资是多少？', id: 1 },
        { title: '在印度发生工伤，怎么申请赔偿？', id: 2 },
        { title: '境外务工遇到纠纷，该找中国使馆吗？', id: 3 },
        { title: '约翰内斯堡工地受伤，医疗费谁承担？', id: 4 },
        { title: '在圣保罗打工，被无故辞退有补偿吗？', id: 5 }
      ],
      functionList: [
        { title: '法律速查手册', path: '/pages/brics-law/quick-guide' },
        { title: '合同翻译助手', path: '/pages/brics-law/contract-translate' },
        { title: '紧急情况指引', path: '/pages/brics-law/emergency-guide' },
        { title: '维权案例库', path: '/pages/brics-law/case-library' }
      ]
    };
  },
  methods: {
    handleSearch() {
      // 搜索逻辑
      if (this.searchText) {
        uni.showToast({ title: '搜索：' + this.searchText, icon: 'none' });
      }
    },
    goQuestionDetail(item) {
      // 跳转到问题详情页
      uni.navigateTo({ url: `/pages/brics-law/question-detail?id=${item.id}` });
    },
    goFunction(path) {
      // 跳转到功能页面
      uni.navigateTo({ url: path });
    }
  }
};
</script>

<style lang="scss">
page{
	overflow: hidden;
	height: 100vh;
}

.global-bg {
background-color: #EEF7F8;
max-height: 100vh;
	overflow: hidden;
}

.global-bg {
padding-top: 5vh;
min-height: 80vh;
padding: 0.4rem 0.3rem;
display: flex;
flex-wrap: wrap;
justify-content: center;
}
.search-box,
.hot-question,
.function-grid {
  margin-bottom: 0.3rem; // 你可以根据需要调整这个值
  // width: 100%; // 确保每个模块占满一行，避免flex自动分配宽度
}

/* 搜索框 */
.search-box {
  display: flex;
  align-items: center;
  background: #fff;
  
  border-radius: 12px;
  padding:0 17px 0 17px;
  width: 351px;
  height: 35px;
  
  box-sizing: border-box;
  input {
    flex: 1;
    font-size: 16px;
    color: #999;
  }
  
  image {
    width: 20px;
    height: auto;
  }
}

/* 高频问题 */
.hot-question {
  
  width: 324px;
  height: 255px;
  .section-title {
    font-size: 16px;
    font-weight: 700;
    color: #6FD0E0;
    margin-bottom: 0.3rem;
  }
  .question-list {
	  background-image: linear-gradient(180deg,#C9FAFF,#EEF7F8);
	  padding:0 30px 0 30px;
	  box-sizing: border-box;
	  border-radius: 12px;
    .question-item {
      display: flex;
      justify-content: space-between;
      align-items: center;
      height: 38px;
      border-bottom: 1px solid #f0f0f0;
	  
      &:last-child {
        border-bottom: none;
      }
      .question-text {
        font-size: 14px;
        color: #333;
        flex: 1;
      }
      .arrow-icon {
        width: 0.24rem;
        height: auto;
        margin-left: 0.2rem;
      }
    }
  }
}

/* 功能卡片 */
.function-grid {
  display: grid;
  grid-template-columns: 1fr 1fr;
  gap: 0.3rem;
  .function-card {
    background: linear-gradient(135deg, #6FD0E0 0%, #A3E3F0 100%);
    border-radius:12px;
	width: 154px;
    height: 117px;
    display: flex;
    align-items: center;
    justify-content: center;
    .card-text {
      font-size: 18px;
      color: #fff;
      font-weight: 600;
    }
  }
}

@media screen and (max-height: 580px) {
	
	.function-grid {
		margin-top: -20px;
	  display: grid;
	  grid-template-columns: 1fr 1fr;
	  gap: 0.3rem;
	  .function-card {
	    background: linear-gradient(135deg, #6FD0E0 0%, #A3E3F0 100%);
	    border-radius:12px;
		width: 134px;
	    height: 97px;
	    display: flex;
	    align-items: center;
	    justify-content: center;
	    .card-text {
	      font-size: 18px;
	      color: #fff;
	      font-weight: 600;
	    }
	  }
	}
	
}
</style>