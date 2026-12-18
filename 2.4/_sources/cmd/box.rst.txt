.. index:: ! box
.. _box:

box
===

:说明: ``box`` 设置研究范围。

:使用方法:

::

   BOX LEFT <float> RIGHT <float> BOTTOM <float> HEIGHT <float> [KN=<float>] [KS=<float>] [FRIC=<float>]

其中：

- ``LEFT`` ``RIGHT`` ：研究范围的左、右边界 x 坐标
- ``BOTTOM`` ``HEIGHT`` ：研究范围的下、上边界 y 坐标。注意 ``HEIGHT`` 是上边界的坐标，不是高度，
  例如 ``BOTTOM 1.0e-3 HEIGHT 12000.0`` 表示 y 方向 1.0e-3～12000.0
- ``KN`` ``KS`` ``FRIC`` ：研究范围边界的法向刚度系数、切向刚度系数、摩擦系数。可选参数，默认值均为 ``0.0``

数值可以加括号，如 ``RIGHT (51000.0)`` ，括号会被忽略（见首页 :doc:`/index` 中的脚本约定）。

.. note::

    软件中坐标不支持负数，研究范围应从正坐标开始，例如 ``LEFT 0.0 BOTTOM 0.0`` 或 ``LEFT 1.0e-3 BOTTOM 1.0e-3`` 。

.. warning::

    计算过程中，颗粒一旦超出研究范围，程序会报错退出。设置研究范围时，要给颗粒的运动（如挤压抬升、同构造沉积）留出足够的空间。

:实例:

::

   # 设置研究范围：x 方向 0.0～41000.0，y 方向 0.0～11000.0
   BOX left 0.0 right 41000.0 bottom 0.0 height 11000.0 kn=0e10 ks=0e10 fric 0.00

   # 厘米尺度的模型（见 构造模拟 中的 与物理模拟对比实验）
   BOX left 0.5e-3 right 615.0e-3 bottom 0.5e-3 height 160.0e-3 kn=1.5e4 ks=1.5e4 fric 0.3

BOX 一般紧跟在 :doc:`start` 或 :doc:`load` 、 ``SET disk`` 之后，在建立挡板墙、生成颗粒之前设置，完整示例见 :ref:`firstexample` 。
