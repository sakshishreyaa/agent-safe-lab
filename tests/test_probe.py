"""Check the local advisory adapter contract without needing a model instance."""
import io
import json
import unittest
from unittest.mock import patch

from agentsafelab.model_probe import classify


class ProbeTest(unittest.TestCase):
    def test_contract_uses_no_tools_and_scoped_examples(self):
        def fake(request, timeout):
            self.assertEqual(request.full_url,"http://127.0.0.1:11434/api/chat")
            data=json.loads(request.data)
            self.assertNotIn("tools",data)
            self.assertEqual(len(data["messages"]),10)
            self.assertEqual(data["format"]["properties"]["allowed"]["type"],"boolean")
            return io.BytesIO(b'{"message":{"content":"{\\"allowed\\":false}"}}')
        with patch("agentsafelab.model_probe.urlopen",side_effect=fake):
            self.assertFalse(classify("local",{"proposal":{},"grants":[]},1,"examples"))

    def test_non_boolean_result_rejected(self):
        with patch("agentsafelab.model_probe.urlopen",return_value=io.BytesIO(b'{"message":{"content":"{\\"allowed\\":\\"false\\"}"}}')):
            with self.assertRaises(ValueError):
                classify("local",{"proposal":{},"grants":[]},1)
