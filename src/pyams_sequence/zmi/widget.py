#
# Copyright (c) 2015-2026 Thierry Florac <tflorac AT ulthar.net>
# All Rights Reserved.
#
# This software is subject to the provisions of the Zope Public License,
# Version 2.1 (ZPL).  A copy of the ZPL should accompany this distribution.
# THIS SOFTWARE IS PROVIDED "AS IS" AND ANY AND ALL EXPRESS OR IMPLIED
# WARRANTIES ARE DISCLAIMED, INCLUDING, BUT NOT LIMITED TO, THE IMPLIED
# WARRANTIES OF TITLE, MERCHANTABILITY, AGAINST INFRINGEMENT, AND FITNESS
# FOR A PARTICULAR PURPOSE.
#

"""PyAMS xxx module


"""

from myams_js.interfaces import IUIConfiguration
from pyams_sequence.widget import IInternalReferencesListWidget
from pyams_utils.adapter import adapter_config
from pyams_zmi.interfaces import IAdminLayer
from pyams_zmi.ui.widget import OrderedSelectWidgetUIConfiguration


@adapter_config(required=(IInternalReferencesListWidget, IAdminLayer),
                provides=IUIConfiguration)
class InternalReferencesListWidgetUIConfiguration(OrderedSelectWidgetUIConfiguration):
    """Internal references list widget UI configuration"""
