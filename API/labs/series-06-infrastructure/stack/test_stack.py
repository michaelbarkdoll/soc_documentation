"""Run with python3 stack/test_stack.py. All checks use local test doubles."""
import json
import os
from unittest import TestCase, main, mock

import stack


class GuardTests(TestCase):
    def test_private_keys_never_become_compose_values(self):
        with mock.patch.dict(os.environ, {"SIU_AI_KEY": "fictional",
                                          "S06_TOKEN": "sk-" + "a" * 64}):
            fields = json.loads(stack.credentials())
            self.assertEqual(set(fields), {"SIU_AI_KEY", "S06_TOKEN"})
            self.assertFalse(set(fields).intersection(stack.ENV))

    def test_refuse_reused_credential(self):
        fake = "sk-" + "0" * 64
        with mock.patch.dict(os.environ, {"SIU_AI_KEY": fake, "S06_TOKEN": fake}):
            with self.assertRaises(RuntimeError):
                stack.credentials()

    def test_refuse_remote_daemon(self):
        with mock.patch.dict(stack.ENV, {"DOCKER_HOST": "tcp://example.invalid"}):
            with self.assertRaises(RuntimeError):
                stack.validate_host()

    def test_preserve_unrelated_container(self):
        with mock.patch.object(stack.sys, "platform", "linux"), \
             mock.patch.dict(stack.ENV, {"DOCKER_HOST": "unix:///test"}), \
             mock.patch.object(stack, "run", side_effect=["fictional", "{}"]):
            with self.assertRaisesRegex(RuntimeError, "Unrelated"):
                stack.validate_host()

    def test_rollback_requires_both_services(self):
        with mock.patch.object(stack, "credentials", return_value=b"{}"), \
             mock.patch.object(stack, "compose") as control:
            with self.assertRaises(RuntimeError):
                stack.deploy("rollback", [])
            control.assert_not_called()

    def test_failure_is_local(self):
        with mock.patch.object(stack, "credentials", return_value=b"{}"), \
             mock.patch.object(stack, "compose") as control, \
             mock.patch.object(stack, "check", side_effect=[200, 503]), \
             mock.patch.object(stack, "snapshot", return_value={"proxy": 200, "client": 503}), \
             mock.patch.dict(stack.ENV, {}), mock.patch("builtins.print"):
            stack.deploy("break", ["client", "proxy"])
            self.assertEqual(stack.ENV["S06_PROXY_PORT"], "18639")
            for action in control.call_args_list:
                self.assertNotIn("proxy", action.args)
                self.assertIn("client", action.args)


if __name__ == "__main__":
    main()
