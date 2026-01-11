<script setup>
import { computed } from 'vue';

// 可以通过 props 接收卡片内容，方便复用
const props = defineProps({
  title: {
    type: String,
    default: '合同扫描仪'
  },
  description: {
    type: String,
    default: '合同智能核查\n风险一键预警'
  },
  icon: {
    type: String,
    default: ''
  }
});

// 计算图片路径
const iconPath = computed(() => {
  if (!props.icon) return '';
  return new URL(`../assets/general/ServiceFeatureCard/${props.icon}`, import.meta.url).href;
});
</script>

<template>
  <div class="service-feature-card">
    <div class="card-icon">
      <img v-if="icon" :src="iconPath" alt="" class="card-icon-img">
      <div v-else class="icon-placeholder"></div>
    </div>
    <h3 class="card-title">{{ title }}</h3>
    <p class="card-description">{{ description }}</p>
  </div>
</template>

<style scoped>
.service-feature-card {
  width: 301px;
  height: 411px;
  background-color: #ffffff;

  border-radius: 12px;
  padding: 40px 20px;
  box-sizing: border-box;
  display: flex;
  flex-direction: column;
  align-items: center;
  justify-content: flex-start;
  box-shadow: 0 4px 12px rgba(145, 141, 141, 0.8);
}

.card-icon {
  margin-bottom: 30px;
}

.icon-placeholder {
  width: 120px;
  height: 120px;
  background: linear-gradient(135deg, #6EE2F2 0%, #D8F6FF 100%);
  border-radius: 20px;
  display: flex;
  align-items: center;
  justify-content: center;
  font-size: 48px;
  color: white;
}

.card-icon-img {
  width: 120px;
  height: 120px;
  object-fit: contain;
}

.card-title {
  font-size: 24px;
  font-weight: bold;
  color: #333333;
  margin-bottom: 20px;
  text-align: center;
}

.card-description {
  font-size: 16px;
  color: #666666;
  line-height: 1.8;
  text-align: center;
  white-space: pre-line;
}
</style>