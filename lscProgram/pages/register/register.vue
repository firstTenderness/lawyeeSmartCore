<template>
  <title-bar title="登录" img="" BackPage="/pages/login/login"></title-bar>
  <view class="login-page">
    <!-- logo区域 -->
    <view class="logo-section">
      <image src="/static/logo.png" mode="widthFix"></image>
      <view class="logo-title">法意智核</view>
    </view>

	<view class="login-content">

    <!-- 输入区域 -->
		<view class="input-group">
		  <input type="number" placeholder="请输入手机号" class="input-item" v-model="phone" />
		  <view class="code-wrap">
			<input type="number" placeholder="请输入验证码" class="input-item code-input" v-model="code" />
			<button class="get-code-btn" @click="getCode" :disabled="isCodeDisabled">{{codeText}}</button>
		  </view>
		</view>

		<!-- 登录按钮 -->
		<button class="login-btn" @click="handleLogin()">登录</button>

		<!-- 协议勾选 -->
		<view class="agreement">
		  <radio></radio>
		  <text>我已阅读并同意</text>
		  <text class="link">《用户协议》</text>
		  <text>与</text>
		  <text class="link">《用户隐私协议》</text>
		</view>
	</view>
  </view>
</template>

<script>
export default {
  data() {
    return {
      phone: "", // 手机号
      code: "", // 验证码
      isAgree: false, // 协议勾选状态
      isCodeDisabled: false, // 验证码按钮是否禁用
      codeText: "获取验证码" // 验证码按钮文字
    };
  },
  methods: {
    // 获取验证码
    getCode() {
      if (!this.phone || !/^1[3-9]\d{9}$/.test(this.phone)) {
        uni.showToast({ title: "请输入正确的手机号", icon: "none" });
        return;
      }
      // 倒计时逻辑
      this.isCodeDisabled = true;
      let count = 60;
      this.codeText = `${count}s后重新获取`;
      const timer = setInterval(() => {
        count--;
        this.codeText = `${count}s后重新获取`;
        if (count <= 0) {
          clearInterval(timer);
          this.isCodeDisabled = false;
          this.codeText = "获取验证码";
        }
      }, 1000);
      // 这里加请求后端获取验证码的接口
      // uni.request({ url: 'xxx', data: { phone: this.phone }})
    },
    // 登录
    handleLogin() {
      if (!this.phone) {
        uni.showToast({ title: "请输入手机号", icon: "none" });
        return;
      }
      if (!this.code) {
        uni.showToast({ title: "请输入验证码", icon: "none" });
        return;
      }
      if (!this.isAgree) {
        uni.showToast({ title: "请同意用户协议", icon: "none" });
        return;
      }
      // 这里加登录请求接口
      // uni.request({
      //   url: 'xxx',
      //   data: { phone: this.phone, code: this.code },
      //   success: (res) => {
      //     uni.setStorageSync('userInfo', res.data);
      //     uni.navigateBack(); // 登录成功返回上一页
      //   }
      // })
    }
  }
};
</script>

<style lang="scss">
	page{
		overflow: hidden;
		height: 100vh;
	}
	.login-page {
	  min-height: 100vh;
	  max-height: 100vh;
	  overflow: hidden;
	  background-color: #fff;
	  padding:12vh 30px 0 30px;
	  display: flex;
	  flex-direction: column;
	  align-items: center;
	  z-index: 100;
	}
	
	/* logo区域 */
	.logo-section {
	  display: flex;
	  flex-direction: column;
	  align-items: center;
	  image {
	    width: 5rem;
		height: auto;
		margin-bottom: 10px;
	  }
	  .logo-title {
	    font-size: 36px;
	    font-weight: 700;
	  }
	}
	
	.login-content{
		position: fixed;
		bottom: 14vh;
		// left: 0;
		// right: 0;
	}
	
	/* 输入区域 */
	.input-group {
	  width: 100%;
	  .input-item {
	    width: 100%;
	    height: 46.5px;
	    line-height: 46.5px;
	    padding: 0 0.4rem;
	    border: 1px solid #ddd;
	    border-radius: 0.2rem;
	    margin-bottom: 0.4rem;
	    font-size: 14px;
	    box-sizing: border-box;
	  }
	  .code-wrap {
	    display: flex;
	    justify-content: space-between;
		position: relative;
	    .code-input {
	      width: 65%;
	      margin-bottom: 0;
	    }
	    .get-code-btn {
	      width: 32%;
	      height: 46.5px;
	      line-height: 46.5px;
	      background-color: #6fd0e0;
	      color: #fff;
	      border: none;
	      border-radius: 0.2rem;
	      font-size: 12px;
		  
		  position: absolute;
		  right: 0;
	    }
	  }
	}
	
	/* 登录按钮 */
	.login-btn {
	  width: 100%;
	  height: 47px;
	  line-height: 47px;
	  background-color: #6fd0e0;
	  color: #fff;
	  border: none;
	  border-radius: 0.2rem;
	  font-size: 20px;
	  margin: 0.6rem 0;
	}
	
	/* 协议区域 */
	.agreement {
	  display: flex;
	  align-items: center;
	  font-size: 10px;
	  color: #999;
	  radio {
	    transform: scale(0.8);
	    margin-right: 0.1rem;
	  }
	  .link {
	    color: #6fd0e0;
	  }
	}
</style>