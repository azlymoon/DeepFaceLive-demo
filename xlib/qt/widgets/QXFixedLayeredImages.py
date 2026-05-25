from typing import List, Union

import numpy as np
from PyQt6.QtCore import *
from PyQt6.QtGui import *
from PyQt6.QtWidgets import *
from ..gui.from_np import QImage_from_np
from .QXWidget import QXWidget


class QXFixedLayeredImages(QXWidget):
    """
    A widget to show multiple stacked images in fixed area

    all images must have the same aspect ratio
    """
    def __init__(self, fwidth, height, fit_to_widget=False):
        fwidth = int(fwidth)
        height = int(height)
        super().__init__(size_policy=('expanding', 'expanding') if fit_to_widget else None,
                         minimum_size=(1, 1) if fit_to_widget else None)
        self._fwidth = fwidth
        self._height = height
        self._fit_to_widget = fit_to_widget
        self._qp = QPainter()
        self._images : List = []

    def clear_images(self):
        self._images : List = []
        self.update()

    def add_image(self, image, name=None):
        """
         image  QImage
                QPixmap
                np.ndarray  of uint8 dtype
        """
        saved_ref = None

        if not isinstance(image, QImage) and not isinstance(image, QPixmap):
            if isinstance(image, np.ndarray):
                saved_ref = image
                image = QImage_from_np(image)
            else:
                raise ValueError(f'Unsupported type of image {image.__class__}')

        self._images.append( (image, saved_ref) )
        self.update()

    def sizeHint(self):
        return QSize(self._fwidth, self._height)

    def paintEvent(self, event):
        super().paintEvent(event)

        qp = self._qp
        qp.begin(self)
        qp.setRenderHint(QPainter.RenderHint.SmoothPixmapTransform)

        if self._fit_to_widget:
            rect = self.rect()
            w = rect.width()
            h = rect.height()
        else:
            w = self._fwidth
            h = self._height

        if w <= 0 or h <= 0:
            qp.end()
            return

        a = w/h

        for image, _ in self._images:

            size = image.size()
            ap = size.width() / size.height()

            if ap > a:
                ph_fit = h * (a / ap)
                rect = QRect(0, int(round((h - ph_fit) / 2)), w, max(1, int(round(ph_fit))) )
            elif ap < a:
                pw_fit = w * (ap / a)
                rect = QRect(int(round((w - pw_fit) / 2)), 0, max(1, int(round(pw_fit))), h )
            else:
                rect = QRect(0, 0, w, h)

            if isinstance(image, QImage):
                qp.drawImage(rect, image, image.rect())
            elif isinstance(image, QPixmap):
                qp.drawPixmap(rect, image, image.rect())

        qp.end()
