import subprocess

import ffmpeg
import pytest


class _FakeProcess:
    returncode = 0

    def communicate(self, input=None, timeout=None):
        return b'{}', b''

    def poll(self):
        return 0


@pytest.fixture
def popen_kwargs(monkeypatch):
    calls = []

    def fake_popen(*args, **kwargs):
        calls.append(kwargs)
        return _FakeProcess()

    monkeypatch.setattr(subprocess, 'Popen', fake_popen)
    return calls


def _stream(filename='in.mp4'):
    return ffmpeg.input(filename).output('out.mp4')


def test_run_async_stdin_is_devnull_by_default(popen_kwargs):
    ffmpeg.run_async(_stream())
    assert len(popen_kwargs) == 1
    assert popen_kwargs[0]['stdin'] is subprocess.DEVNULL


def test_run_async_pipe_stdin_is_pipe(popen_kwargs):
    ffmpeg.run_async(_stream(), pipe_stdin=True)
    assert len(popen_kwargs) == 1
    assert popen_kwargs[0]['stdin'] is subprocess.PIPE


@pytest.mark.parametrize('filename', ['pipe:', 'pipe:0', '-'])
def test_run_async_stdin_input_inherits_stdin(popen_kwargs, filename):
    ffmpeg.run_async(_stream(filename))
    assert len(popen_kwargs) == 1
    assert popen_kwargs[0]['stdin'] is None


@pytest.mark.parametrize('filename', ['pipe:', 'pipe:0', '-'])
def test_run_async_stdin_input_with_pipe_stdin_is_pipe(popen_kwargs, filename):
    ffmpeg.run_async(_stream(filename), pipe_stdin=True)
    assert len(popen_kwargs) == 1
    assert popen_kwargs[0]['stdin'] is subprocess.PIPE


def test_run_stdin_is_devnull_by_default(popen_kwargs):
    ffmpeg.run(_stream())
    assert len(popen_kwargs) == 1
    assert popen_kwargs[0]['stdin'] is subprocess.DEVNULL


def test_run_with_input_is_pipe(popen_kwargs):
    ffmpeg.run(_stream(), input=b'x')
    assert len(popen_kwargs) == 1
    assert popen_kwargs[0]['stdin'] is subprocess.PIPE


def test_probe_stdin_is_devnull_by_default(popen_kwargs):
    ffmpeg.probe('in.mp4')
    assert len(popen_kwargs) == 1
    assert popen_kwargs[0]['stdin'] is subprocess.DEVNULL


@pytest.mark.parametrize('filename', ['pipe:', 'pipe:0', '-'])
def test_probe_pipe_filename_inherits_stdin(popen_kwargs, filename):
    ffmpeg.probe(filename)
    assert len(popen_kwargs) == 1
    assert popen_kwargs[0]['stdin'] is None


def test_probe_with_input_is_pipe(popen_kwargs):
    ffmpeg.probe('pipe:', input=b'x')
    assert len(popen_kwargs) == 1
    assert popen_kwargs[0]['stdin'] is subprocess.PIPE
