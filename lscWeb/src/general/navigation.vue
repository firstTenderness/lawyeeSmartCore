<script setup></script>
<template>
  <div class="navigation">
    <div class="logo">
        <img src="../assets/navigation/logo.png">
        <span>法意智核</span>
    </div>
  </div>
</template>
<style scoped>
    .navigation {
        display: flex;
        background-color: #f5f5f5;

        width: 100vw;
        height: 72px;
        padding: 0 77px 0 77px;

        align-items: center;
    }

    .logo {
        display: flex;
        align-items: center;
    }
    .logo img{
        width: 48px;
        height: 48px;
        margin-right: 3px;
    }
    .logo span{
        font-size: 32px;
        line-height: 40px;
        font-weight: bold;
        color: #000000;
    }
</style>
