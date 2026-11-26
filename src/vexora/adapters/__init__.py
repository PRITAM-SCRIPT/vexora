"""Adapter classes by tool name (docs/09_TOOL_CONTRACTS.md section 7)."""

from __future__ import annotations

from vexora.adapters.amass import AmassAdapter
from vexora.adapters.assetfinder import AssetfinderAdapter
from vexora.adapters.base import BaseToolAdapter, BinaryAdapter, HttpAdapter
from vexora.adapters.cdncheck import CdncheckAdapter
from vexora.adapters.certspotter import CertspotterAdapter
from vexora.adapters.chaos import ChaosAdapter
from vexora.adapters.crtsh import CrtshAdapter
from vexora.adapters.dig import DigAdapter
from vexora.adapters.dnspython import DnsPythonAdapter
from vexora.adapters.dnsreaper import DnsreaperAdapter
from vexora.adapters.dnsx import DnsxAdapter
from vexora.adapters.ffuf import FfufAdapter
from vexora.adapters.findomain import FindomainAdapter
from vexora.adapters.gau import GauAdapter
from vexora.adapters.github_subdomains import GithubSubdomainsAdapter
from vexora.adapters.gospider import GospiderAdapter
from vexora.adapters.gowitness import GowitnessAdapter
from vexora.adapters.hackertarget import HackertargetAdapter
from vexora.adapters.hakrawler import HakrawlerAdapter
from vexora.adapters.httprobe import HttprobeAdapter
from vexora.adapters.httpx_tech import HttpxTechAdapter
from vexora.adapters.httpx_tool import HttpxAdapter
from vexora.adapters.katana import KatanaAdapter
from vexora.adapters.masscan import MasscanAdapter
from vexora.adapters.massdns import MassdnsAdapter
from vexora.adapters.naabu import NaabuAdapter
from vexora.adapters.nikto import NiktoAdapter
from vexora.adapters.nmap import NmapAdapter
from vexora.adapters.nuclei import NucleiAdapter
from vexora.adapters.otx import OtxAdapter
from vexora.adapters.puredns import PurednsAdapter
from vexora.adapters.pyprobe import PyprobeAdapter
from vexora.adapters.pyscan import PyscanAdapter
from vexora.adapters.rustscan import RustscanAdapter
from vexora.adapters.smap import SmapAdapter
from vexora.adapters.subfinder import SubfinderAdapter
from vexora.adapters.subjs import SubjsAdapter
from vexora.adapters.subzy import SubzyAdapter
from vexora.adapters.tlsx import TlsxAdapter
from vexora.adapters.unfurl import UnfurlAdapter
from vexora.adapters.urlfinder import UrlfinderAdapter
from vexora.adapters.urlscan import UrlscanAdapter
from vexora.adapters.wafw00f import Wafw00fAdapter
from vexora.adapters.waybackurls import WaybackurlsAdapter
from vexora.adapters.webanalyze import WebanalyzeAdapter
from vexora.adapters.whatweb import WhatwebAdapter

ADAPTERS: dict[str, type[BaseToolAdapter]] = {
    "crtsh": CrtshAdapter,
    "certspotter": CertspotterAdapter,
    "otx": OtxAdapter,
    "hackertarget": HackertargetAdapter,
    "dnspython": DnsPythonAdapter,
    "pyprobe": PyprobeAdapter,
    "pyscan": PyscanAdapter,
    "subfinder": SubfinderAdapter,
    "assetfinder": AssetfinderAdapter,
    "httpx": HttpxAdapter,
    "naabu": NaabuAdapter,
    "dnsx": DnsxAdapter,
    "tlsx": TlsxAdapter,
    "katana": KatanaAdapter,
    "gau": GauAdapter,
    "httprobe": HttprobeAdapter,
    "webanalyze": WebanalyzeAdapter,
    "cdncheck": CdncheckAdapter,
    "waybackurls": WaybackurlsAdapter,
    "hakrawler": HakrawlerAdapter,
    "gospider": GospiderAdapter,
    "subjs": SubjsAdapter,
    "urlfinder": UrlfinderAdapter,
    "unfurl": UnfurlAdapter,
    "wafw00f": Wafw00fAdapter,
    "whatweb": WhatwebAdapter,
    "httpx_tech": HttpxTechAdapter,
    "nuclei": NucleiAdapter,
    "dnsreaper": DnsreaperAdapter,
    "subzy": SubzyAdapter,
    "ffuf": FfufAdapter,
    "nmap": NmapAdapter,
    "rustscan": RustscanAdapter,
    "smap": SmapAdapter,
    "masscan": MasscanAdapter,
    "urlscan": UrlscanAdapter,
    "amass": AmassAdapter,
    "findomain": FindomainAdapter,
    "chaos": ChaosAdapter,
    "github_subdomains": GithubSubdomainsAdapter,
    "dig": DigAdapter,
    "massdns": MassdnsAdapter,
    "puredns": PurednsAdapter,
    "gowitness": GowitnessAdapter,
    "nikto": NiktoAdapter,
}

__all__ = ["ADAPTERS", "BaseToolAdapter", "BinaryAdapter", "HttpAdapter"]
