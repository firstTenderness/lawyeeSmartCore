<script setup>
// 定义props，用于接收导航链接数据
const props = defineProps({
  navLinks: {
    type: Array,
    default: () => [
      { name: '首页', href: '#' },
      { name: '功能', href: '#' },
      { name: '案例', href: '#' },
      { name: '关于我们', href: '#' }
    ]
  }
});

// 平滑滚动到指定位置
const scrollToSection = (href) => {
  if (href === '#') {
    // 滚动到页面顶部
    window.scrollTo({
      top: 0,
      behavior: 'smooth'
    });
  } else if (href.startsWith('#')) {
    const target = document.querySelector(href);
    if (target) {
      target.scrollIntoView({
        behavior: 'smooth',
        block: 'start'
      });
    }
  }
};
</script>
<template>
  <div class="navigation">
    <div class="logo">
        <img src="../assets/navigation/img/logo.png">
        <span>法意智核</span>
    </div>
    
    <!-- 导航链接 -->
    <div class="nav-links">
        <a 
            v-for="(link, index) in navLinks" 
            :key="index" 
            :href="link.href" 
            class="nav-link"
            @click.prevent="scrollToSection(link.href)"
        >
            {{ link.name }}
        </a>
    </div>
  </div>
</template>
<style scoped>
    .navigation {
        display: flex;
        align-items: center;
        justify-content: space-between;
        background-color: #f5f5f5;
        height: 72px;
        padding: 0 77px;
        position: sticky;
        top: 0;
        z-index: 1000;
        box-shadow: 0 2px 10px rgba(0, 0, 0, 0.1);
    }
    
    /* 导航链接容器 */
    .nav-links {
        display: flex;
        gap: 30px;
    }
    
    /* 单个导航链接 */
    .nav-link {
        text-decoration: none;
        font-size: 18px;
        color: #333333;
        font-weight: 500;
        position: relative;
    }
    
    /* 确保悬停时文字颜色不变 */
    .nav-link:hover {
        color: #333333;
    }
    
    /* 导航链接悬停效果 - 下划线动画 */
    .nav-link::after {
        content: '';
        position: absolute;
        bottom: -5px;
        left: 0;
        width: 0;
        height: 2px;
        background-color: #6EE2F2;
        transition: width 0.3s ease;
    }
    
    .nav-link:hover::after {
        width: 100%;
    }

    .logo {
        display: flex;
        align-items: center;
    }
    .logo img{
        width: 41px;
        height: 41px;
        margin-right: 3px;
    }
    .logo span{
        font-size: 32px;
        line-height: 40px;
        font-weight: bold;
        color: #000000;
    }
</style>
