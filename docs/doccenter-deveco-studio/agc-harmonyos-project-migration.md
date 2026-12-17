[官网原文](https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/agc-harmonyos-project-migration)

[]()[]()  
# 历史工程转换为端云一体化开发工程
 

如您此前已经创建了非端云一体化开发工程，希望直接转换为端云一体化开发工程，可执行如下操作：
 

- [创建一个端云一体化开发工程](https://developer.huawei.com/consumer/cn/doc/doccenter-deveco-studio/agc-harmonyos-clouddev-devproject)，其中工程的类型（HarmonyOS应用或元服务）必须与您历史工程类型一致，同时Bundle name必须指定为您历史工程的Bundle name。在创建端云一体化开发工程过程中，该Bundle name会关联到HarmonyOS 开发者中心应用、项目等云端资源。

- 打开创建的端云一体化开发工程，右击端开发工程“Application”，选择“Open In > Explorer”，打开工程文件所在的目录。
![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/0b/v3/fDsmrK-JQNK78-mLtNhk4w/zh-cn_image_0000002214858725.png)
 

- []()[]()删除端云一体化开发工程的端侧工程目录“Application”。
[]()[]()![image](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a2/v3/_dCd9rwHREq4pLMspLP9rg/zh-cn_image_0000002277950390.png)
 

- 将历史工程目录（如“MyApplication30”）拷贝至[步骤3](#li104559101267)的端云一体化开发工程目录下，并改名为“Application”。

- 重新打开端云一体化开发工程，可发现历史工程的端侧代码已迁移至端云一体化开发工程。
