#!/usr/bin/env python3
"""
Membership Platform Deployment Validator
Checks deployment readiness BEFORE Stripe keys are available
Run: python3 validate_deployment.py
"""

import os
import sys
import subprocess
from pathlib import Path
from dataclasses import dataclass
from typing import List, Tuple

@dataclass
class CheckResult:
    name: str
    passed: bool
    message: str
    fixable: bool = False

class DeploymentValidator:
    def __init__(self, project_root: Path):
        self.root = project_root
        self.results: List[CheckResult] = []
        
    def run(self) -> bool:
        """Run all checks and return True if ready for deployment"""
        print("🏗️  Membership Platform Deployment Validator\n")
        
        self.check_docker_files()
        self.check_backend_structure()
        self.check_frontend_build()
        self.check_environment_config()
        self.check_stripe_integration()
        self.check_content_modules()
        self.check_toolkits()
        
        return self._print_summary()
    
    def check_docker_files(self):
        """Verify Docker configuration exists and is valid"""
        files = [
            self.root / "docker-compose.yml",
            self.root / "backend" / "Dockerfile",
            self.root / "frontend" / "Dockerfile",
        ]
        
        all_exist = all(f.exists() for f in files)
        
        if all_exist:
            self.results.append(CheckResult(
                "Docker Configuration",
                True,
                "All Docker files present (docker-compose.yml, backend/Dockerfile, frontend/Dockerfile)"
            ))
        else:
            missing = [f.name for f in files if not f.exists()]
            self.results.append(CheckResult(
                "Docker Configuration",
                False,
                f"Missing: {', '.join(missing)}",
                fixable=True
            ))
    
    def check_backend_structure(self):
        """Verify backend FastAPI structure"""
        required = [
            self.root / "backend" / "app" / "main.py",
            self.root / "backend" / "app" / "api" / "v1" / "checkout.py",
            self.root / "backend" / "app" / "api" / "v1" / "content.py",
            self.root / "backend" / "app" / "models" / "user.py",
        ]
        
        missing = [f.name for f in required if not f.exists()]
        
        if not missing:
            self.results.append(CheckResult(
                "Backend Structure",
                True,
                "FastAPI backend structure complete"
            ))
        else:
            self.results.append(CheckResult(
                "Backend Structure",
                False,
                f"Missing files: {', '.join(missing)}",
                fixable=True
            ))
    
    def check_frontend_build(self):
        """Check if frontend has been built"""
        dist = self.root / "frontend" / "dist"
        
        if dist.exists() and any(dist.iterdir()):
            # Count files
            html_files = list(dist.glob("*.html"))
            self.results.append(CheckResult(
                "Frontend Build",
                True,
                f"Production build ready ({len(html_files)} HTML files in dist/)"
            ))
        else:
            self.results.append(CheckResult(
                "Frontend Build",
                False,
                "Frontend not built. Run: cd frontend && npm run build",
                fixable=True
            ))
    
    def check_environment_config(self):
        """Check environment configuration"""
        env_example = self.root / "backend" / ".env.example"
        env_prod = self.root / "backend" / ".env.production"
        
        if env_prod.exists():
            self.results.append(CheckResult(
                "Environment Config",
                True,
                ".env.production exists"
            ))
        elif env_example.exists():
            self.results.append(CheckResult(
                "Environment Config",
                False,
                ".env.production missing. Create from .env.example",
                fixable=True
            ))
        else:
            self.results.append(CheckResult(
                "Environment Config",
                False,
                "No environment configuration found",
                fixable=True
            ))
    
    def check_stripe_integration(self):
        """Check Stripe integration files"""
        setup_script = self.root / "scripts" / "setup-stripe.py"
        checkout_api = self.root / "backend" / "app" / "api" / "v1" / "checkout.py"
        
        if setup_script.exists() and checkout_api.exists():
            self.results.append(CheckResult(
                "Stripe Integration",
                True,
                "Stripe setup script and checkout API ready (needs STRIPE_SECRET_KEY to run)"
            ))
        else:
            self.results.append(CheckResult(
                "Stripe Integration",
                False,
                "Missing Stripe integration files",
                fixable=True
            ))
    
    def check_content_modules(self):
        """Verify content modules exist"""
        modules_dir = self.root / "content" / "modules"
        
        if modules_dir.exists():
            mdx_files = list(modules_dir.glob("*.mdx"))
            if len(mdx_files) >= 5:
                self.results.append(CheckResult(
                    "Content Modules",
                    True,
                    f"{len(mdx_files)} content modules ready"
                ))
            else:
                self.results.append(CheckResult(
                    "Content Modules",
                    False,
                    f"Only {len(mdx_files)} modules. Recommend 5+ for launch",
                    fixable=True
                ))
        else:
            self.results.append(CheckResult(
                "Content Modules",
                False,
                "Content modules directory missing",
                fixable=True
            ))
    
    def check_toolkits(self):
        """Verify tier toolkits exist"""
        toolkits_dir = self.root / "toolkits"
        required_tiers = ["blueprint", "builder", "architect"]
        
        existing = []
        for tier in required_tiers:
            if (toolkits_dir / tier).exists():
                existing.append(tier)
        
        if len(existing) == 3:
            self.results.append(CheckResult(
                "Tier Toolkits",
                True,
                "All 3 tier toolkits present (blueprint, builder, architect)"
            ))
        else:
            self.results.append(CheckResult(
                "Tier Toolkits",
                False,
                f"Missing tiers: {set(required_tiers) - set(existing)}",
                fixable=True
            ))
    
    def _print_summary(self) -> bool:
        """Print results and return overall status"""
        passed = sum(1 for r in self.results if r.passed)
        failed = sum(1 for r in self.results if not r.passed)
        
        print("\n" + "="*50)
        print("VALIDATION RESULTS")
        print("="*50 + "\n")
        
        for r in self.results:
            status = "✅" if r.passed else "❌"
            print(f"{status} {r.name}")
            print(f"   {r.message}")
            if not r.passed and r.fixable:
                print(f"   🔧 Fixable: Yes")
            print()
        
        print("="*50)
        print(f"SUMMARY: {passed} passed, {failed} failed")
        print("="*50 + "\n")
        
        if failed == 0:
            print("🚀 READY FOR DEPLOYMENT")
            print("\nNext steps:")
            print("1. Add STRIPE_SECRET_KEY to Infisical")
            print("2. Run: python3 scripts/setup-stripe.py")
            print("3. Deploy via Coolify")
            return True
        else:
            print("⚠️  NOT READY FOR DEPLOYMENT")
            print(f"\nFix the {failed} failed checks above, then re-run.")
            return False


if __name__ == "__main__":
    # Find project root
    script_dir = Path(__file__).parent
    project_root = script_dir.parent
    
    validator = DeploymentValidator(project_root)
    ready = validator.run()
    
    sys.exit(0 if ready else 1)
