[官网原文](https://developer.huawei.com/consumer/cn/doc/doccenter-dev-faq/faqs-arkgraphics-2d-7)

[]()[]()  
# 解码后数据帧送显的两种方式
 


- 方式一：使用 [NativeImage](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/native-image-guidelines) 和 [XComponent surface 模式](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/video-decoding#surface模式)。步骤如下：

- 将 NativeImage 对应的 NativeWindow 与解码器绑定（surface 模式）。

- 获取解码器输出的纹理。

- 通过 [OpenGL](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/opengl) 将纹理写入 XComponent surface 实现显示。

 

- 方式二：缓冲模式 + XComponent 表面模式，解码器输出的缓冲区通过 OpenGL 写入 XComponent 表面实现显示。
