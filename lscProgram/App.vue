<script>
export default {
  onLaunch: function () {
    console.log("App Launch");
  },
  onShow: function () {
    console.log("App Show");
  },
  onHide: function () {
    console.log("App Hide");
  },
};
</script>

<style>
/*每个页面公共css */
view {
  margin: 0;
  padding: 0;
}

page {
  /* 微信小程序默认滚动机制会自动处理滚动，不需要手动设置overflow */
  /* 移除所有可能影响默认滚动的样式 */
  background-color: #D7FAFF;
}

.global-bg {
  width: 100%;
  min-height: 100vh;
  box-sizing: border-box;
  /* background: linear-gradient(0deg, #D7FAFF 20%, #FFFFFF 50%,#D7FAFF 80%); */
  background-attachment: fixed;
}
</style>
