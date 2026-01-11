<script setup>
    import ServiceFeatureCard from '../general/ServiceFeatureCard.vue'
    
    // 卡片数据
    const featureCards = [
        {
            id: 1,
            title: '合同扫描仪',
            description: '合同智能核查\n风险一键预警',
            icon: '1-1.png'
        },
        {
            id: 2,
            title: '方言助手',
            description: '口语 / 方言智能转译\n实现零门槛法律咨询',
            icon: '1-2.png'
        },
        {
            id: 3,
            title: '证据收纳盒',
            description: '碎片化证据智能归集\n生成规范化维权清单',
            icon: '1-3.png'
        },
        {
            id: 4,
            title: '金砖法律库',
            description: '跨境劳务政策智能匹配\n精准对接当地法律',
            icon: '1-4.png'
        }
    ];
    

    const caseImages = [];

    for (let i = 0; i < 4; i++) {
        caseImages.push({
            id: i + 1,
            image: new URL(`../assets/homePage/img/lehalAid/2-${i + 2}.png`, import.meta.url).href
        });
    };
    
    // 援助卡片数据
    const aidCards = [
        {
            id: 1,
            title: '法律AI助手',
            description: '智能法律咨询',
            icon: new URL('../assets/homePage/img/lehalAid/2-1.png', import.meta.url).href,
            hasSpecialBadge: true
        },
        {
            id: 2,
            title: '案例检索分析',
            description: '检索案例，精准分析',
            radioIcon: new URL('../assets/homePage/img/lehalAid/2-6.png', import.meta.url).href,
            hasSpecialBadge: false
        },
        {
            id: 3,
            title: '法律条款解释',
            description: '法条专业解读',
            radioIcon: new URL('../assets/homePage/img/lehalAid/2-6.png', import.meta.url).href,
            hasSpecialBadge: false
        },
        {
            id: 4,
            title: '零门槛咨询',
            description: '无需专业知识，轻松问法律',
            radioIcon: new URL('../assets/homePage/img/lehalAid/2-6.png', import.meta.url).href,
            hasSpecialBadge: false
        }
    ];
    
    // 左侧工具卡片数据
    const leftTools = [
        {
            id: 1,
            name: '法律咨询流程',
            icon: new URL('../assets/homePage/img/caseConsultPanel/3-1.png', import.meta.url).href
        },
        {
            id: 2,
            name: '权益查询工具',
            icon: new URL('../assets/homePage/img/caseConsultPanel/3-2.png', import.meta.url).href
        },
        {
            id: 3,
            name: '案例解析',
            icon: new URL('../assets/homePage/img/caseConsultPanel/3-3.png', import.meta.url).href
        },
        {
            id: 4,
            name: '使用指南',
            icon: new URL('../assets/homePage/img/caseConsultPanel/3-4.png', import.meta.url).href
        }
    ];
    
    // 右侧流程卡片数据
    const rightProcesses = [
        {
            id: 1,
            name: '劳动仲裁流程'
        },
        {
            id: 2,
            name: '薪资拖欠维权'
        },
        {
            id: 3,
            name: '工伤赔偿指南'
        }
    ];
    
    // 友情链接数据
    const friendLinks = [
        {
            id: 1,
            name: '司法部',
            url: '#'
        },
        {
            id: 2,
            name: '国家监察委员会',
            url: '#'
        },
        {
            id: 3,
            name: '裁判文书网',
            url: '#'
        }
    ];
</script>
<template>
    <!-- 首页主要内容 -->
    <div class="main-content">
        <div class="feature-title">
            <div class="headline">
                <img src="../assets/homePage/img/mainContent/headline.png" alt="法意智核">
            </div>
            <div class="subheading">
                让法律维权像聊天一样简单—AI赋能每个人的权益保护
            </div>
        </div>
        <div class="feature-item">
            <ul class="feature-card-list">
                <li 
                    v-for="card in featureCards" 
                    :key="card.id" 
                    class="feature-card-item"
                >
                    <ServiceFeatureCard 
                        :title="card.title"
                        :description="card.description"
                        :icon="card.icon"
                    />
                </li>
            </ul>
        </div>
    </div>

    <!-- 法律援助服务 -->
    <div class="legal-aid-section">
        <div class="background">
            <img src="../assets/homePage/img/lehalAid/back-L.png" class="background-left">
            <img src="../assets/homePage/img/lehalAid/back-R.png" class="background-right">
        </div>
        <div class="legal-aid-content">
            <!-- 标题 -->
            <div class="legal-aid-title">
                <img src="../assets/homePage/img/lehalAid/headine.png" alt="法律援助">
            </div>
            
            <!-- 中间案例故事库 -->
            <div class="case-story-library">
                <h3>案例故事库</h3>
                <div class="case-images">
                    <div 
                        v-for="img in caseImages" 
                        :key="img.id"
                        class="case-img"
                        :style="{
                            backgroundImage: `url(${img.image})`
                        }"
                    ></div>
                </div>
            </div>
            
            <div class="aid-cards-container">
                <div 
                    v-for="card in aidCards" 
                    :key="card.id"
                    class="aid-card"
                >
    
                    <template v-if="card.hasSpecialBadge">
                        <div class="card-icon">
                            <img :src="card.icon" :alt="card.title">
                        </div>
                        <div class="card-content">
                            <h4>{{ card.title }}</h4>
                            <p>{{ card.description }}</p>
                        </div>
                    </template>
           
                    <template v-else>
                        <div class="card-radio">
                            <div class="radio-circle"></div>
                            <span>{{ card.title }}</span>
                        </div>
                        <div class="card-content">
                            
                            <p>{{ card.description }}</p>
                        </div>
                    </template>
                </div>

            </div>

        </div>
    </div>
    
    <!-- 案例咨询服务 -->
    <div class="case-consult-panel">
        <div class="case-consult-content">
            <!-- 左侧内容 -->
            <div class="case-consult-left">
                <div 
                    v-for="tool in leftTools" 
                    :key="tool.id"
                    class="consult-tool"
                >
                    <div class="tool-icon">
                        <img :src="tool.icon" :alt="tool.name">
                    </div>
                    <span class="tool-name">{{ tool.name }}</span>
                </div>
            </div>
            
            <!-- 中间手机图片和按钮 -->
            <div class="phone-container">
                <img src="../assets/homePage/img/caseConsultPanel/phone.png" alt="案例故事">
                <button class="consult-similar-btn">咨询类似问题</button>
            </div>
            
            <!-- 右侧内容 -->
            <div class="case-consult-right">
                <div 
                    v-for="process in rightProcesses" 
                    :key="process.id"
                    class="process-card"
                >
                    <span class="process-name">{{ process.name }}</span>
                </div>
            </div>
        </div>
    </div>
    
    <!-- 页脚推广栏 -->
    <div class="footer-promotion-bar">
        <div class="promotion-text">
            <h2 class="promotion-title">法意智核</h2>
            <p class="promotion-subtitle">让维权不再困难</p>
        </div>
        

        <div class="promotion-right">  
            <div class="qr-code">二维码</div>     
            <button class="experience-btn">立刻体验</button>
        </div>
    </div>

    <!-- 页脚 -->
    <div class="footer-bar">
        <!-- 左侧品牌 -->
        <div class="footer-brand">
            <div class="brand-icon">
                <img src="../assets/navigation/img/logo.png" alt="法意智核">
            </div>
            <span class="brand-name">法意智核</span>
        </div>
        
        <!-- 分隔线 -->
        <div class="footer-divider"></div>
        
        <!-- 右侧内容 -->
        <div class="footer-right">
            <div class="footer-section">
                <h3 class="section-title">联系我们</h3>
                <div class="contact-info">
                    <div class="contact-item">
                        <span>电话：12345679011</span>
                    </div>
                    <div class="contact-item">
                        <span>微信：</span>
                        <div class="wechat-qr">二维码</div>
                    </div>
                </div>
            </div>
            
            <!-- 友情链接 -->
            <div class="footer-section">
                <h3 class="section-title">友情链接</h3>
                <ul class="links-list">
                    <li 
                        v-for="link in friendLinks" 
                        :key="link.id"
                        class="link-item"
                    >
                        <a :href="link.url">{{ link.name }}</a>
                    </li>
                </ul>
            </div>
        </div>
    </div>
</template>


<style scoped>
    @import '../css/homePage/mainContent.css';
    @import '../css/homePage/legalAid.css';
    @import '../css/homePage/caseConsultPanel.css';
    @import '../css/homePage/footerPromotion.css';
    @import '../css/homePage/footer.css';
</style>


<style scoped>
    li{
        list-style: none;
    }

</style>

