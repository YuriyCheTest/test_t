from elements.base_element import BaseElement


class Stream(BaseElement):
    """
    Class for work with video stream elements on page
    """

    @property
    def type_of(self) -> str:
        """
        """
        return "stream"