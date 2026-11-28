import pathlib

import ffmpeg


def test_output_filename_starting_with_dash_gets_file_prefix():
    args = ffmpeg.input('in.avi').output('-out.gif').get_args()
    assert args == ['-i', 'in.avi', 'file:-out.gif']


def test_output_stdout_dash_unchanged():
    assert ffmpeg.input('in.avi').output('-').get_args()[-1] == '-'


def test_output_pipe_unchanged():
    args = ffmpeg.input('in.avi').output('pipe:1', format='gif').get_args()
    assert args[-1] == 'pipe:1'


def test_output_dash_inside_filename_unchanged():
    assert ffmpeg.input('in.avi').output('out-.gif').get_args()[-1] == 'out-.gif'


def test_output_pathlike_starting_with_dash_gets_file_prefix():
    args = ffmpeg.input('in.avi').output(pathlib.Path('-out.gif')).get_args()
    assert args[-1] == 'file:-out.gif'
