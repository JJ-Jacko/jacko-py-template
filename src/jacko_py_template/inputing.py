"""Input operations"""

from typing import List

from jacko_py_template.other import keywords_in_text


__all__ = ["Inputer"]


keywords_confirm = ["yeah", "yes", "ys", "y"]
keywords_negative = ["no", "n"]


class Inputer:
    @staticmethod
    def texts(prompt: str, max_length: int = None) -> List[str | None]:
        """
        Get a list of consecutive input texts. Press Enter to stop input.
        获取连续的输入文本的列表，直接回车则停止输入

        Args:
            max_length:
            The maximum allowed length. Input stops when exceeded.
            允许的最大长度，超过则停止输入
        """
        
        print(f"{15 * '-'} {prompt} {15 * '-'}")
        
        results: List[str] = []
        if max_length:
            for i in range(max_length):
                text = input(f"{max_length - i} >> ")

                if not text:
                    break
                
                if text in results:
                    raise ValueError("The same content is not allowed")
                
                results.append(text)
            
        else:
            while True:
                text = input(">> ")

                if not text:
                    break
                
                if text in results:
                    raise ValueError("The same content is not allowed")
                
                results.append(text)
            
        return results
    
    @staticmethod
    def long_text(prompt: str) -> str:
        """
        Get a long text input. Press Enter twice to stop input.
        获取连续的输入文本，直接回车则停止输入
        """

        inputs = Inputer.texts(prompt)

        return '\n'.join(inputs)
    
    @staticmethod
    def select(prompt: str, options: List[str]):
        """
        Get the user input option.
        获取用户输入选项

        Args:
            options: 预设选项

        Returns:
            index: The index of the option. 对应选项索引
        """
        
        while True:
            text = input(prompt)

            if text in options:
                return options.index(text)

    @staticmethod
    def confirm(prompt: str):
        """
        Get the user confirmation.
        获取用户是否确定
        """
        
        while True:
            text = input(prompt)
            text_lowered = text.lower()

            if keywords_in_text(keywords_confirm, text_lowered):
                return True
            elif keywords_in_text(keywords_negative, text_lowered):
                return False
            else:
                continue
