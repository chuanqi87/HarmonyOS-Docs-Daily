[官网原文](https://developer.huawei.com/consumer/cn/doc/doccenter-games/games-quickgame-interact-card-debug-0000002351893585)

[]()[]()  
# 打包测试
 

[]()[]()
#### 准备工作


- [下载](https://developer.huawei.com/consumer/cn/doc/doccenter-games/games-quickgame-tool-download-0000002351893589)并安装最新的快游戏开发者工具。

- 准备HarmonyOS 6.0.0 Release及以上版本的手机设备，且要求手机设备登录已实名认证的华为账号。

- 提前将带有互动卡片入口的HarmonyOS 5.0及以上游戏安装在手机设备上。

 
 
[]()[]()
#### 操作步骤

快游戏开发者工具支持运行创新互动卡片，具体步骤如下：

- 请使用登录手机设备相同的华为账号登录快游戏开发者工具。

- 在工具界面左侧点击“打开项目”，选择工程项目后，点击“确定”。
[]()[]()![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/5/v3/maEnaX4LS12I1P3iPidwDg/zh-cn_image_0000002399696033.png)
 

- 快游戏开发者工具连接手机后，点击“开始运行”，工具将编译快游戏，并向手机推送快游戏rpk包。
[]()[]()![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/12/v3/wU3hxu8WS2ey6Te1Vqq5Pw/zh-cn_image_0000002366336098.png)
 

- 完成推送后，手机弹出文件管理界面，选择rpk包后点击“完成”。 


 | 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/1a/v3/hT1UDl8PRMO_dDRdLxoNuw/zh-cn_image_0000002399815913.png)
   |     |     |    
  
 
 

- 在手机桌面长按HarmonyOS 5.0及以上游戏的图标，在弹出的提示框中选择“卡片”。 


 | 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a4/v3/_zYATqsVQ9GDvsqxisWhJg/zh-cn_image_0000002366176234.png)
   |     |     |    
  
 
 

- 在弹出的窗口中点击“添加至桌面”，创新互动卡片添加至桌面。 


 | 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ad/v3/zmnewyaOTpKjB2z58EXsBg/zh-cn_image_0000002399696037.png)
   |     |     |    
  
 
 

- 在桌面上点击互动卡片。 


 | 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c0/v3/a1-06vjXSLuObnwblTXjLg/zh-cn_image_0000002366336102.png)
   |     |     |    
  
 
 

- 首次打开创新互动卡片将弹出隐私协议授权窗口，点击“同意”。
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a/v3/zNFBGVzdR3ygIMvwdbVX4A/note_3.0-zh-cn.png) 

若当前华为账号同意过该隐私协议，后续使用该华为账号登录的游戏将不会再弹出隐私协议窗口。
 

  


 | 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/48/v3/7LBIKjLWQLqk6mh-zn14wQ/zh-cn_image_0000002399815917.png)
   |     |     |    
  
 
 

- 在卡片上完成游戏内容的交互。若玩家关闭卡片后再想重新打开卡片，需从快游戏开发者工具中重新推送rpk包至手机端。 


 | 
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a4/v3/a8p_QHVARtOTStHURlG-pw/zh-cn_image_0000002366176238.png)
   |     |     |    
  
 
 

- 确保运行效果符合预期后，在顶部菜单栏点击“构建 > 打包正式包”生成用于上架华为应用市场的RPK包，具作打包步骤请参见[打包正式版本](https://developer.huawei.com/consumer/cn/doc/doccenter-games/games-quickgame-tool-build-formal-0000002317894976)。
