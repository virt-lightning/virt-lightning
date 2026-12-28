from textwrap import dedent
from unittest.mock import Mock

from virt_lightning.api import ssh_config


def check_ssh_config(domain, expected):
    config = Mock(libvirt_uri="test:///default")
    domain.context = "fake"
    domain.username = "dummy"
    domain.ipv4 = "1.0.0.1/24"
    assert ssh_config(config, context="fake") == expected


# Check that `vl ssh_config` works at all
def test_ssh_config_no_key_path(domain):
    check_ssh_config(
        domain,
        dedent("""\
        Host a
            Hostname 1.0.0.1
            User dummy
        """),
    )


# Check that adding a ssh key file actually adds it to the `vl ssh_config` output
def test_ssh_config_key_path(domain):
    domain.ssh_key_file = "~/dummy/key/path"
    check_ssh_config(
        domain,
        dedent("""\
        Host a
            Hostname 1.0.0.1
            User dummy
            IdentityFile ~/dummy/key/path
        """),
    )
