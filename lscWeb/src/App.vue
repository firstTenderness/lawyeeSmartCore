<script setup>
    import Navigation from './general/navigation.vue'
    import HomeSection from './homePage/HomeSection.vue'
    
    // 定义导航链接数据
    const navLinks = [
        { name: '首页', href: '#' },
        { name: '功能', href: '#feature-section' },
        { name: '案例', href: '#legal-aid-section' },
        { name: '关于我们', href: '#footer-promotion-bar' }
    ];
</script>
<template>
    <div class="home-page">
        <Navigation :nav-links="navLinks" id="hero" />
        <div class="HomeSection">
            <HomeSection />
        </div>
    </div>
</template>

<style scoped>
</style>
