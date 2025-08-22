import numpy as np
import os
import re
from copy import deepcopy

class ScriptParser:
    def __init__(self, np_map):
        self.map = np_map
        self.map_shape = np_map.shape[::-1]
        self.position = self.detect_start_position()  # [x, y]
        self.raw_results = []

        self.command_dict = {
            'goleft': 0,
            'goup': 1,
            'goright': 2,
            'godown': 3
        }

        self.way_check = {
            'left_way': 'goleft',
            'up_way': 'goup',
            'right_way': 'goright',
            'down_way': 'godown'
        }
        
    def detect_start_position(self):
        start_x = np.where(self.map == 10)[1][0]
        start_y = np.where(self.map == 10)[0][0]
        return [start_x, start_y]

    def execute(self, content, start_line_index = 1, times = 1, past_results = []):
        # check content is list | if not => split by \n
        if isinstance(content, str):
            content = content.replace('\t', '    ').split('\n')
        elif isinstance(content, list):
            content = [line.replace('\t', '    ') for line in content]

        results = self.execute_parse(content)
        if isinstance(results, list):
            return {'status': 'OK', 'results': results, 'raw_results': self.raw_results}
        elif isinstance(results, dict):
            return results

    def execute_parse(self, content, start_line_index = 1, times = 1, past_results = []):
        results = []

        # repeat time
        for _ in range(times):
            Indent_word = False
            if_else_function_check = None
            skip_mode = False  # invalid if statement then skip block
            loop_mode = False  # False: if / True: loop

            for line_index, line in enumerate(content):
                # skip invalid if statement block
                if skip_mode == True and (line[:4] == '    ' or len(line) == 0):
                    continue

                # append sub-function code
                elif Indent_word and (line[:4] == '    ' or len(line) == 0):
                    sub_content.append(line[4:])

                 # Error when not Indent_word but there are indent
                elif not Indent_word and (line[:4] == '    '):
                    return {'status': 'Error', 'reason': 'line {} "{}" unexpected indent.'.format(start_line_index + line_index, line)}

                else:
                    # when collect sub-content then process sub-function
                    if Indent_word and (line[:4] != '    ' or len(line) != 0) and not skip_mode:
                        sub_times = sub_times if loop_mode else 1
                        if sum([len(line.strip()) for line in sub_content]) == 0:
                            return {'status': 'Error', 'reason': 'line {} expect indent'.format(function_start_line_index)}

                        sub_function_results = self.execute_sub_function(sub_content, loop_mode, line_index, sub_times, past_results = results)
                        if isinstance(sub_function_results, dict):
                            return sub_function_results
                        results += sub_function_results
                        
                    # cancel invalid if statement and loop mode
                    Indent_word = False
                    skip_mode = False
                    loop_mode = False

                    # if line just \n => skip
                    if len(line) == 0:
                        continue

                    # search special words (if / elif / else / loop)
                    match = re.findall(r'^(if|elif|loop) (\S+):$', line)
                    # when start with loop
                    if len(match) > 0 and match[0][0] == 'loop':
                        Indent_word = True
                        loop_mode = True
                        sub_content = []
                        sub_times = int(match[0][1])

                    # when start with (if / elif / else)
                    elif len(match) > 0 and (match[0][0] == 'if' or match[0][0] == 'elif'):
                        Indent_word = True
                        # check if statement and all past if statement are not execute
                        if self.if_statement_valid_check(match[0][1]) and (if_else_function_check == None or if_else_function_check.get('if') == False):
                            if_else_function_check = {'if': True}
                            sub_content = []

                        # if all past if statments are invalid
                        elif not self.if_statement_valid_check(match[0][1]) and (if_else_function_check == None or if_else_function_check.get('if') == False):
                            if_else_function_check = {'if': False}
                            skip_mode = True
                        
                        # if last if statement is valid => skip current if
                        elif if_else_function_check.get('if') == True:
                            skip_mode = True
                    
                    # if last "if" statement all invalid then execute "else" statement
                    elif line == 'else:':
                        Indent_word = True
                        if if_else_function_check.get('if') == False:
                            sub_content = []
                        else:
                            skip_mode = True

                    # when start with statement
                    else:
                        if_else_function_check = None
                        parse_line_result = self.parse_line(start_line_index + line_index, line)
                        if isinstance(parse_line_result, dict):
                            return parse_line_result
                        results += parse_line_result

                    # store function start line index for execute_sub_function to track error line
                    if Indent_word:
                        function_start_line_index = start_line_index + line_index + 1  # 1 is because sub-statement start after special word

            # when loop sub-content is end of the script then check sub-content
            if Indent_word and (line[:4] != '    ' or len(line) != 0) and not skip_mode:
                sub_times = sub_times if loop_mode else 1
                if sum([len(line.strip()) for line in sub_content]) == 0:
                    return {'status': 'Error', 'reason': 'line {} expect indent'.format(function_start_line_index)}

                sub_function_results = self.execute_sub_function(sub_content, loop_mode, function_start_line_index, sub_times, past_results = results)
                if isinstance(sub_function_results, dict):
                    return sub_function_results
                results += sub_function_results

        return results

    # execute sub function, like (if / elif / else / loop)
    def execute_sub_function(self, sub_content, loop_mode, start_index, sub_times, past_results):
        results = []

        # execute loop function
        if len(sub_content) >= 0 and loop_mode:
            parse_loop_results = self.execute_parse(sub_content, start_index, sub_times, past_results)
            if isinstance(parse_loop_results, dict):
                return parse_loop_results
            results += parse_loop_results

        # execute if else function
        elif len(sub_content) >= 0 and not loop_mode:
            parse_if_results = self.execute_parse(sub_content, start_index, 1, past_results)
            if isinstance(parse_if_results, dict):
                return parse_if_results
            results += parse_if_results

        return results

    # check if statement is check
    def if_statement_valid_check(self, statement):
        match = re.findall(r'^(left_way|right_way|up_way|down_way)\(\)$', statement)
        if len(match) > 0:
            return self.action_check(self.way_check[match[0]], go = False)

    # parse statement
    def parse_line(self, line_index, input_text):
        results = []
        pattern = r'^(goleft|goright|goup|godown)\((\d*)\)$'  # 匹配指令和重复次数的正则表达式模式

        match = re.findall(pattern, input_text)
        for command, count in match:
            if len(count) == 0: 
                results.append(command)
            else:
                results.extend([command] * int(count))

        # if results no actions then must be not parsed
        if len(results) == 0:
            return {'status': 'Error', 'reason': 'line {}  "{}" cannot be parsed.'.format(line_index, input_text)}
        else:
            action_results = []
            self.raw_results += [self.command_dict[action] for action in results]
            for action in results:
                if self.action_check(action):
                    action_results.append(self.command_dict[action])

            return action_results

    # check the way whether can go
    def action_check(self, action, go = True):
        if action == 'goleft':
            next_x, next_y = self.position[0] - 1, self.position[1]
            if next_x >= 0 and self.map[next_y, next_x] <= 11:
                if go:
                    self.position = [next_x, next_y]
                return True

        elif action == 'goup':
            next_x, next_y = self.position[0], self.position[1] - 1
            if next_y >= 0 and self.map[next_y, next_x] <= 11:
                if go:
                    self.position = [next_x, next_y]
                return True

        elif action == 'goright':
            next_x, next_y = self.position[0] + 1, self.position[1]
            if next_x < self.map_shape[0] and self.map[next_y, next_x] <= 11:
                if go:
                    self.position = [next_x, next_y]
                return True

        elif action == 'godown':
            next_x, next_y = self.position[0], self.position[1] + 1
            if next_y < self.map_shape[1] and self.map[next_y, next_x] <= 11:
                if go:
                    self.position = [next_x, next_y]
                return True

        return False

if __name__ == '__main__':
    np_map = np.array([
        [100, 100, 100, 100, 100, 100, 100, 100, 100, 100],
        [100, 70, 91, 90, 90, 90, 90, 92, 70, 100],
        [100, 70, 70, 88, 89, 89, 87, 70, 70, 100],
        [100, 96, 97, 98, 97, 98, 98, 99, 99, 100],
        [100, 95, 96, 95, 99, 97, 96, 98, 98, 100],
        [100, 97, 98, 97, 99, 97, 95, 95, 97, 100],
        [100, 95, 96, 99, 95, 99, 97, 97, 99, 100],
        [100, 97, 97, 96, 96, 96, 97, 96, 97, 100],
        [100, 97, 95, 97, 98, 99, 95, 98, 95, 100],
        [10, 1, 1, 1, 1, 1, 1, 1, 1, -10],
        [100, 96, 96, 95, 95, 95, 99, 98, 96, 100],
        [100, 100, 100, 100, 100, 100, 100, 100, 100, 100]
    ])


    input_dir = 'data'
    for filename in os.listdir(input_dir):
        with open('{}/{}'.format(input_dir, filename), 'r') as f:
            result = ScriptParser(np_map).execute(f.read())
            print('content results: {}'.format(result))


    # with open('{}/{}'.format(input_dir, 'script9.txt'), 'r') as f:
    #     result = ScriptParser(np_map).execute(f.read())
    #     print('content results: {}'.format(result))

    # example 1:
    # content = 'goright(2)\ngoright()\ngoleft()'
    # result = ScriptParser(np_map).execute(content)
    # print(result)