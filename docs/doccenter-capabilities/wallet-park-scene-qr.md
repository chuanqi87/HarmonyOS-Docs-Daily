[官网原文](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/wallet-park-scene-qr)

[]()[]()   
# 生成展示二维码
   
    
用户可以通过钱包动态展示的二维码，实现支付功能，同时支持实时通知扫码结果并刷新页面。
    
     []()[]()     
#### 交互流程
     
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/96/v3/tliowiofTPiCMaB2J1Ia1g/zh-cn_image_0000002810365216.png)
    
    
     []()[]()     
#### 服务端开发
     
接入Wallet Kit服务时，若选择动态二维码方式，开发者服务器需要实现以下服务器接口，以便钱包实时请求二维码，并支持扫码后跳转到结果页。
     
      
- 用户操作钱包进入刷卡页，请求开发者服务器[申请二维码](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/wallet-rest-api-park#申请二维码)。
      
- 钱包使用二维码进行扫码，开发者服务器[通知扫码结果](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/wallet-rest-api-park#通知扫码结果)给钱包服务器，钱包进行扫码结果刷新。
