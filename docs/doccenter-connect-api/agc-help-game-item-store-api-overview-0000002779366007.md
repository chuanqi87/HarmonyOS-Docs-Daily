[官网原文](https://developer.huawei.com/consumer/cn/doc/doccenter-connect-api/agc-help-game-item-store-api-overview-0000002779366007)

[]()[]()   
# 开发概览
   
    
游戏道具商城是直接面向玩家的游戏虚拟商品直购平台，是以黏性型商品为核心的流量阵地，是应用内购买的增强。
    
     []()[]()     
#### 业务流程
     
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/38/v3/fExo_Xy0TT2nGkgKfpszjg/zh-cn_image_0000002323903856.png)
     
      
- 玩家在游戏中心/花瓣轻游点击“购买”，向华为服务器发起查询玩家区服角色信息请求，华为服务器封装玩家的各类参数向开发者提供的[查询玩家区服角色接口](https://developer.huawei.com/consumer/cn/doc/AppGallery-connect-References/agcapi-propapi-getroleinfo-0000002355255377)发起查询玩家区服角色信息的请求。
      
- 开发者接受请求，对接收到的[请求参数](https://developer.huawei.com/consumer/cn/doc/AppGallery-connect-References/agcapi-propapi-getroleinfo-0000002355255377#section1764512695513)进行处理，并校验签名。
      
- 签名校验完成，根据校验结果返回玩家角色区服信息至客户端。
      
- 客户端向华为服务器发起下单请求，华为服务器封装玩家的各类参数向开发者提供的[下单接口](https://developer.huawei.com/consumer/cn/doc/AppGallery-connect-References/agcapi-propapi-order-0000002321296666)发起下单的请求。
      
- 开发者接受请求，对接收到的[请求参数](https://developer.huawei.com/consumer/cn/doc/AppGallery-connect-References/agcapi-propapi-order-0000002321296666#section89871216101211)进行处理，并校验签名。
      
- 签名校验完成，根据校验结果返回payload信息至客户端。
      
- 玩家完成支付，客户端向IAP KIT发起校验支付信息请求。
      
- IAP KIT向IAP 服务器发送支付下单的请求。
      
- 客户端向玩家展示购买效果。
      
- IAP服务器向开发者发送支付完成通知。
      
- 开发者向IAP服务器发送验证订单请求。
      
- IAP服务器向开发者返回订单验证结果。
      
- 成功验证订单后，开发者发货，并向IAP服务器发送发货完成通知。
     
    
    
     []()[]()     
#### 准备工作
    
    
     []()[]()     
#### [h2]获取游戏私钥和公钥
     
若在服务端对账号登录数据进行加签、验签，您需提前记录下游戏公钥和游戏私钥。
     
      
- 登录[HarmonyOS 开发者中心](https://developer.huawei.com/consumer/cn/hdc-console/index.html#/home/)，选择“应用管理”，点击应用名称右侧的![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/72/v3/6Ovfsrx7ThCfzUSqbm3U9g/zh-cn_image_0000002770046084.png)，在筛选列表选择要查询信息的项目下的游戏。
      
- 选择“开放能力配置 > 游戏服务”，记录下游戏公钥与游戏私钥。       
        
- 游戏公钥：RSA公钥，可验证华为游戏服务器的验签结果。
        
- 游戏私钥：RSA私钥，可对登录数据进行加签，并传递给华为游戏服务器。
       
       
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/0b/v3/B-Fc3UYVR0-t5xGkh93MJw/zh-cn_image_0000002770205704.png)

     
    
    
     []()[]()     
#### 开发指导
     
      
- 在HarmonyOS 开发者中心[配置商品](https://developer.huawei.com/consumer/cn/doc/doccenter-distribution/game-center-next-products-manage-0000002660208661)和[配置游戏道具](https://developer.huawei.com/consumer/cn/doc/doccenter-distribution/game-center-next-prop-mall-0000002629897766#section5100104516409)。
      
- 提供[查询玩家区服角色](https://developer.huawei.com/consumer/cn/doc/AppGallery-connect-References/agcapi-propapi-getroleinfo-0000002355255377)接口和[下单](https://developer.huawei.com/consumer/cn/doc/AppGallery-connect-References/agcapi-propapi-order-0000002321296666)接口。
