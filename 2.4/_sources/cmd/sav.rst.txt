.. index:: ! sav
.. _sav:

sav
===

:说明: ``sav`` 将当前计算状态保存为 ZDEM 格式的 ``.sav`` 文件（计算节点），之后可以用 :doc:`restore` 从该节点恢复，继续计算。

:使用方法:

::

    SAV <文件名>.sav

:实例:

::

   # 沉积平衡后，导出颗粒的 x y r 信息，并保存计算节点
   CYC  10000
   EXP  initxyr.dat RANGE GROUP ball_rand
   SAV  initxyr.sav

在另一个脚本中，从该计算节点恢复计算：

::

   RES initxyr.sav

.. note::

    - ``SAV`` 在执行到该行时保存一次。若要在计算过程中按间隔自动保存，使用 :doc:`set` 中的 ``SET sav <int>`` ，或 :doc:`imple` 中的 ``save`` 参数。
    - :doc:`exp` 导出的是 ASCII 格式的颗粒坐标和半径，可由其他软件读取；``.sav`` 是 ZDEM 自身的计算节点，用于 :doc:`restore` 。
