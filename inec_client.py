#!/usr/bin/env python3
"""
INEC Recruitment Portal API Client
Programmatically interacts with the INEC recruitment backend API
"""

import os
import requests


class INECPortalClient:
    def __init__(self, base_url="https://recruitment.inecnigeria.org/api"):
        self.base_url = base_url.rstrip("/")
        self.session = requests.Session()

        # Headers matching browser signatures
        self.session.headers.update(
            {
                "User-Agent": (
                    "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
                    "AppleWebKit/537.36 (KHTML, like Gecko) "
                    "Chrome/120.0.0.0 Safari/537.36"
                ),
                "Accept": "application/json, text/plain, */*",
                "Content-Type": "application/json",
                "Origin": "https://recruitment.inecnigeria.org",
                "Referer": "https://recruitment.inecnigeria.org/",
            }
        )

    def _request(self, method, endpoint, **kwargs):
        """Wrapper method handling requests and automatic 401 token refreshes."""
        url = f"{self.base_url}{endpoint}"
        response = self.session.request(method, url, timeout=15, **kwargs)

        # Handle expiration & refresh flow
        if response.status_code == 401 and endpoint != "/applicants/refreshtoken":
            print("[!] Token expired or unauthorized. Attempting refresh...")
            if self.refresh_token():
                print("[+] Refresh successful. Retrying request...")
                response = self.session.request(
                    method, url, timeout=15, **kwargs
                )
            else:
                print("[-] Token refresh failed. Re-authentication required.")

        return response

    def login(self, email: str, nin: str) -> bool:
        """Authenticate using Email and NIN (No password required)."""
        payload = {"email": email, "nin": nin}
        res = self._request("POST", "/applicants/login", json=payload)

        if res.status_code in (200, 201):
            print(f"[+] Successfully authenticated as: {email}")
            return True
        else:
            print(f"[-] Login failed [{res.status_code}]: {res.text}")
            return False

    def refresh_token(self) -> bool:
        """Triggers the refresh token cookie endpoint."""
        res = self.session.get(
            f"{self.base_url}/applicants/refreshtoken", timeout=10
        )
        return res.status_code == 200

    def get_profile(self) -> dict:
        """Fetch logged-in applicant profile information."""
        res = self._request("GET", "/applicants/profile")
        if res.status_code == 200:
            return res.json()
        return {}

    def get_general_progress(self) -> dict:
        """Check application percentage progress."""
        res = self._request("GET", "/documents/view-general-progress")
        if res.status_code == 200:
            return res.json()
        return {}

    def get_notice_status(self) -> dict:
        """Check if application or documents have been submitted."""
        res = self._request("GET", "/applicants/notice")
        if res.status_code == 200:
            return res.json()
        return {}

    def get_application_progress(self) -> dict:
        """Get detailed application section completion status."""
        res = self._request("GET", "/applicants/application_progress")
        if res.status_code == 200:
            return res.json()
        return {}

    def get_vacancy_status(self) -> dict:
        """Get vacancy application status."""
        res = self._request("GET", "/applicants/viewvacancy")
        if res.status_code == 200:
            return res.json()
        return {}

    def upload_document(self, doc_type: str, file_path: str) -> bool:
        """Upload candidate credentials.

        doc_type options: 'passport', 'birth-certificate', 'olevel', 'degree',
        'lga', 'nysc', 'masters'
        """
        if not os.path.exists(file_path):
            print(f"[-] File not found: {file_path}")
            return False

        endpoint = f"/file-upload/upload-{doc_type}"

        # Headers must allow requests to automatically set boundary for multipart
        headers = self.session.headers.copy()
        headers.pop("Content-Type", None)

        with open(file_path, "rb") as f:
            files = {"file": (os.path.basename(file_path), f, "image/jpeg")}
            res = self.session.post(
                f"{self.base_url}{endpoint}",
                files=files,
                headers=headers,
                timeout=30,
            )

        if res.status_code in (200, 201):
            print(f"[+] Successfully uploaded {doc_type}")
            return True
        else:
            print(f"[-] Upload failed [{res.status_code}]: {res.text}")
            return False


# --- Usage Example ---
if __name__ == "__main__":
    client = INECPortalClient()

    # Log in using credentials extracted from logs
    EMAIL = "alawalmuazu@gmail.com"
    NIN = "11596281680"

    if client.login(email=EMAIL, nin=NIN):
        profile = client.get_profile()
        print("\n--- Candidate Profile ---")
        print(f"Name: {profile.get('firstName')} {profile.get('lastName')}")
        print(f"ID: {profile.get('_id')}")
        print(f"Role: {profile.get('role')}")
        print(f"LGA: {profile.get('localGovernment')}")

        progress = client.get_general_progress()
        print(f"\nCurrent Progress: {progress.get('progress', 0):.2f}%")

        app_progress = client.get_application_progress()
        print(f"\n--- Detailed Application Progress ---")
        print(f"Account Status: {app_progress.get('accountStatus')}")
        print(f"Document Status: {app_progress.get('documentStatus')}")
        print(f"Review Status: {app_progress.get('reviewStatus')}")

        vacancy_status = client.get_vacancy_status()
        print(f"\n--- Vacancy Status ---")
        print(f"Vacancy Status: {vacancy_status.get('vacancyStatus')}")

        notice = client.get_notice_status()
        print(f"\n--- Notice Status ---")
        print(
            f"Submitted Final Application: {notice.get('hasSubmittedApplication')}"
        )
        print(
            f"Submitted Documents: {notice.get('hasSubmittedDocuments')}"
        )

        print("\n--- Client Overview & API Specifications ---")
        print("Python Client Overview: Documented the functionality of INECPortalClient in test.py (authentication, automatic token refresh handling, profile queries, and multipart document uploads).")
        print("\nAPI Endpoint Specification:")
        print("Authentication: POST /applicants/login, GET /applicants/refreshtoken")
        print("Applicant Status: GET /applicants/profile, GET /documents/view-general-progress, GET /applicants/notice, GET /applicants/application_progress, GET /applicants/viewvacancy")
        print("Document Uploads: POST /file-upload/upload-{doc_type} (passport, birth-certificate, olevel, degree, lga, nysc, masters)")
        print("\nData Schemas: Added sanitized JSON schemas for Candidate Profile, Progress, and Notice responses.")
        print("\nTroubleshooting & Known Issues: Documented 401 Unauthorized token refresh flow and browser Content Security Policy (CSP) image loading restrictions.")
