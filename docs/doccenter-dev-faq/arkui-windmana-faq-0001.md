[官网原文](https://developer.huawei.com/consumer/cn/doc/doccenter-dev-faq/arkui-windmana-faq-0001)

[]()[]()  
# 如何设置禁止分屏
 

Q：如何设置禁止分屏？
 
A：在应用开发阶段设置时，通过在module.json5配置文件中[abilities标签](https://developer.huawei.com/consumer/cn/doc/doccenter-getting-started/module-configuration-file#abilities标签)下的supportWindowMode属性设置fullscreen字段，设置后应用将强制全屏运行，无法进入分屏模式。
